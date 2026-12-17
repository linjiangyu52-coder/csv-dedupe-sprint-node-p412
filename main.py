import os

# The entry text: one short Node program. Design, in order of the brief:
# correctness (header peeled and printed once, whole-line compare, first
# occurrence wins, one trailing empty line ignored, newline-terminated
# output), then speed (one read, one indexOf scan, one Set probe per row,
# latin1 so bytes pass through with no UTF-8 decode), then leanness.
PROGRAM = """// One read, one indexOf scan, one Set probe per row.
import {readFileSync,writeFileSync,readdirSync,mkdirSync} from 'node:fs';
const file=readdirSync('/input').find(f=>f.endsWith('.in'));
let csv=readFileSync('/input/'+file,'latin1'); // byte-faithful, no decode
if(csv.endsWith('\\n\\n'))csv=csv.slice(0,-1); // ignore one trailing empty line
mkdirSync('/output',{recursive:true});
const out='/output/'+file.slice(0,-3)+'.out',nl=csv.indexOf('\\n');
if(nl<0){ // header only, or empty
  writeFileSync(out,csv?csv+'\\n':'','latin1');
}else{
  const rows=[csv.slice(0,nl)],seen=new Set(); // header once, unchanged
  for(let s=nl+1;s<csv.length;){
    let e=csv.indexOf('\\n',s); if(e<0)e=csv.length;
    const row=csv.slice(s,e),size=seen.size; // whole line, as-is
    seen.add(row);
    if(seen.size>size)rows.push(row); // first occurrence wins
    s=e+1;
  }
  writeFileSync(out,rows.join('\\n')+'\\n','latin1');
}
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(PROGRAM)
print(len(PROGRAM))
