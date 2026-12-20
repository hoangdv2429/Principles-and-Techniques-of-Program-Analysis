-- Bộ lọc pandoc cho bản ghép:
-- 1. code nội dòng (tên file, đường dẫn) được phép xuống dòng sau / _ . -
-- 2. link tới file trong repo chỉ giữ chữ (PDF không mở được đường dẫn tương đối)
local function esc(s)
  s = s:gsub("\\", "\0")
  s = s:gsub("([{}$&#%%_])", "\\%1")
  s = s:gsub("%^", "\\^{}"):gsub("~", "\\textasciitilde{}")
  s = s:gsub("\0", "\\textbackslash{}")
  return s
end

function Code(el)
  local t = esc(el.text)
  t = t:gsub("([/%.%-])", "%1\\allowbreak{}"):gsub("\\_", "\\_\\allowbreak{}")
  return pandoc.RawInline("latex", "\\texttt{" .. t .. "}")
end

function Link(el)
  if el.target:match("^https?://") then return el end
  return el.content
end

-- tên dài có dấu gạch dưới trong chữ thường (vd. Actor_relationship_game): cho xuống dòng sau "_"
function Str(el)
  if el.text:find("_") then
    return pandoc.RawInline("latex", (esc(el.text):gsub("\\_", "\\_\\allowbreak{}")))
  end
end

-- bảng từ 8 cột không có độ rộng: pandoc không cho xuống dòng nên cột cuối tràn khỏi trang (bảng CRediT). Chia theo bề rộng trang.
function Table(t)
  local n = #t.colspecs
  if n < 8 then return nil end
  for _, c in ipairs(t.colspecs) do
    if c[2] then return nil end
  end
  local moi = {}
  for i, c in ipairs(t.colspecs) do
    moi[i] = {c[1], i == 1 and 0.24 or 0.76 / (n - 1)}
  end
  t.colspecs = moi
  return t
end
