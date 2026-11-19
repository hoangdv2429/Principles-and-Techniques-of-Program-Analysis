"""Chạy CLI master-ba với model qua Codex + ChatGPT Plus (không dùng API trả tiền, không sửa clone).

    PYTHONPATH=~/work/master-ba/src .venv/bin/python masterba_codex.py --root DIR <lệnh masterba...>

CodexLLM thay AnthropicLLM: master-ba bắt model gọi một tool có JSON schema; ở đây schema được đưa vào
prompt, Codex trả JSON, pydantic kiểm. Sai schema -> LLMOutputError (master-ba coi như phản hồi gate
và cho writer viết lại); lỗi hạn mức/kết nối -> LLMError (master-ba escalate, chạy tiếp bằng --resume).
Mỗi lần gọi ghi một dòng vào $APLUS_CALLS (mặc định ~/work/results/Aplus/llm_calls.tsv).
"""
import json, os, re, subprocess, sys, tempfile, time
from pathlib import Path

from masterba import cli
from masterba.llm import LLMError, LLMOutputError, LLMResult

CX = str(Path.home() / "work/tools/codex/lib/node_modules/@openai/codex/node_modules/@openai/"
         "codex-linux-x64/vendor/x86_64-unknown-linux-musl/bin/codex")
MODEL = os.environ.get("APLUS_MODEL", "gpt-6.1-sol")
EFFORT = os.environ.get("APLUS_EFFORT", "medium")
CALLS = Path(os.environ.get("APLUS_CALLS", Path.home() / "work/results/Aplus/llm_calls.tsv"))
QUOTA_RE = re.compile(r"usage_limit_reached|usage limit|hit your usage|quota_exceeded|429 Too Many", re.I)

INSTRUCTIONS = """You are acting as a structured-output model for an automated pipeline.
Do not run commands, do not read or write files, do not use any tool. Answer from the text below only.

Return the result of the tool `{tool}` as ONE JSON object that validates against this JSON Schema
(object `{name}`). Output only the JSON object: no prose, no Markdown fences.

<json_schema>
{schema}
</json_schema>

<system>
{system}
</system>

<user>
{user}
</user>
"""


def _json_object(text: str):
    text = text.strip()
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text)
    i, j = text.find("{"), text.rfind("}")
    if i < 0 or j < i:
        raise ValueError("no JSON object in the reply")
    return json.loads(text[i:j + 1])


class CodexLLM:
    def __init__(self, model: str | None = None) -> None:
        # Bỏ qua tên model kiểu Anthropic master-ba truyền vào; model khoá theo APLUS_MODEL.
        self.model = MODEL

    def generate(self, *, system, user, output, tool_name):
        prompt = INSTRUCTIONS.format(tool=tool_name, name=output.__name__,
                                     schema=json.dumps(output.model_json_schema(), ensure_ascii=False),
                                     system=system, user=user)
        t0 = time.time()
        with tempfile.TemporaryDirectory(prefix="mbcx-") as d:
            last = Path(d) / "last.txt"
            cmd = [CX, "exec", "--ignore-user-config", "--ignore-rules", "--model", self.model,
                   "-c", f"model_reasoning_effort={EFFORT}", "-c", "web_search=disabled",
                   "-c", "features.multi_agent=false", "-c", "features.apps=false",
                   "-c", "features.memories=false", "-c", "features.hooks=false",
                   "--sandbox", "read-only", "--skip-git-repo-check", "--json",
                   "--output-last-message", str(last), "-C", d, "-"]
            p = subprocess.run(cmd, input=prompt, text=True, capture_output=True,
                               env=dict(os.environ, CODEX_HOME=str(Path.home() / "work/codex-home")),
                               timeout=float(os.environ.get("APLUS_TIMEOUT", 1800)))
            reply = last.read_text() if last.exists() else ""
        tin = tout = 0
        for line in p.stdout.splitlines():
            try:
                ev = json.loads(line)
            except ValueError:
                continue
            u = ev.get("usage") or {}
            tin += u.get("input_tokens", 0) or 0
            tout += (u.get("output_tokens", 0) or 0)
        status = "ok"
        try:
            if p.returncode != 0 or not reply.strip():
                blob = p.stdout[-4000:] + p.stderr[-4000:]
                status = "quota" if QUOTA_RE.search(blob) else f"rc={p.returncode}"
                raise LLMError(f"codex exec failed ({status}): {p.stderr.strip()[-500:]}")
            try:
                value = output.model_validate(_json_object(reply))
            except Exception as exc:  # JSON hỏng hoặc sai schema
                status = "bad_output"
                raise LLMOutputError(f"model output does not fit {output.__name__}: {exc}"[:4000],
                                     tin, tout) from exc
            return LLMResult(value, tin, tout)
        finally:
            CALLS.parent.mkdir(parents=True, exist_ok=True)
            new = not CALLS.exists()
            with open(CALLS, "a") as f:
                if new:
                    f.write("time\tlabel\ttool\tmodel\teffort\tsecs\tin_tokens\tout_tokens\tstatus\n")
                f.write(f"{time.strftime('%Y-%m-%dT%H:%M:%S%z')}\t{os.environ.get('APLUS_LABEL', '')}\t"
                        f"{tool_name}\t{self.model}\t{EFFORT}\t{time.time() - t0:.0f}\t{tin}\t{tout}\t{status}\n")


if __name__ == "__main__":
    sys.exit(cli.main(sys.argv[1:], llm_factory=lambda model: CodexLLM(model)))
