-- dump PoB spec.lua to JSON-ish lines: table|idx|name|type|list|refTo
local spec = dofile(arg[1])
for t, cols in pairs(spec) do for i, c in ipairs(cols) do
  print(t.."|"..i.."|"..tostring(c.name).."|"..tostring(c.type).."|"..tostring(c.list).."|"..tostring(c.refTo or "").."|"..tostring(c.width)) end end
