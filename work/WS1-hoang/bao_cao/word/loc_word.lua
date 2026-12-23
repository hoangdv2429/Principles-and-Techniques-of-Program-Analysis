-- Bộ lọc pandoc cho bản Word: trích dẫn theo số của bản PDF, bỏ link tới tệp trong repo.
local so = {}
local f = assert(io.open(os.getenv("SO_TRICH_DAN")))
for l in f:lines() do local k, n = l:match("^(%S+)\t(%d+)$"); so[k] = tonumber(n) end
f:close()

function RawInline(el)
  if el.format == "html" then return {} end
  if el.format == "openxml" then return nil end -- dấu tab ở danh sách thành viên trên bìa (dung_word.py)
  local ks = el.text:match("^\\cite[tp]?{([^}]*)}$")
  if not ks then error("LaTeX nội dòng chưa hỗ trợ: " .. el.text) end
  local ds = {}
  for k in ks:gmatch("[^,%s]+") do
    assert(so[k], "không có số trích dẫn cho " .. k)
    ds[#ds + 1] = so[k]
  end
  table.sort(ds)
  local out, i = pandoc.List({pandoc.Str("[")}), 1
  local function link(n) return pandoc.Link({pandoc.Str(tostring(n))}, "#ref-" .. n) end
  while i <= #ds do
    local j = i
    while ds[j + 1] == ds[j] + 1 do j = j + 1 end
    if i > 1 then out:insert(pandoc.Str(", ")) end
    out:insert(link(ds[i]))
    if j == i + 1 then out:insert(pandoc.Str(", ")); out:insert(link(ds[j]))
    elseif j > i + 1 then out:insert(pandoc.Str("–")); out:insert(link(ds[j])) end
    i = j + 1
  end
  out:insert(pandoc.Str("]"))
  return out
end

function RawBlock(el)
  if el.format == "html" then return {} end -- ghi chú <!-- --> của người viết, bản PDF cũng bỏ
  if el.format ~= "openxml" then error("khối LaTeX chưa hỗ trợ: " .. el.text:sub(1, 80)) end
end

function Link(el)
  if el.target:match("^https?://") or el.target:match("^#ref%-") then return el end
  return el.content
end
