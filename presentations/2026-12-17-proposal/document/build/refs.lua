function Div(el)
  if el.classes:includes('refs') then
    if FORMAT:match('latex') then
      local out = {pandoc.RawBlock('latex','\\begin{hangparas}{1.5em}{1}\\small')}
      for _,b in ipairs(el.content) do table.insert(out,b) end
      table.insert(out, pandoc.RawBlock('latex','\\end{hangparas}'))
      return out
    elseif FORMAT:match('docx') then
      el.attributes['custom-style']='Bibliography'
      return el
    end
  end
  if el.classes:includes('keybox') then
    local title = el.attributes['title'] or ''
    if FORMAT:match('latex') then
      local env = (title == '') and 'keyboxnt' or 'keybox'
      local open = (title == '') and '\\begin{keyboxnt}' or ('\\begin{keybox}{'..title..'}')
      local out = {pandoc.RawBlock('latex',open)}
      for _,b in ipairs(el.content) do table.insert(out,b) end
      table.insert(out, pandoc.RawBlock('latex','\\end{'..env..'}'))
      return out
    else
      local out = {}
      if title ~= '' then out = {pandoc.Para({pandoc.Strong({pandoc.Str(title)})})} end
      for _,b in ipairs(el.content) do table.insert(out,b) end
      return pandoc.Div(out, {['custom-style']='Block Text'})
    end
  end
end
