const fs = require('node:fs')
const path = require('node:path')
const assert = require('node:assert/strict')
const vm = require('node:vm')
const fields = {}
const env = {Option:class {},document:{getElementById(id){
  return fields[id] ??= {value:'',options:[''],add(o){this.options.push(o)},scrollIntoView(){},
    children:Array.from({length:10},()=>({focus(){}}))}
}}}
env.window=env
const html=fs.readFileSync(path.join(__dirname,'../docs/index.html'),'utf8')
assert.doesNotMatch(html,/setInterval|Little Green Thieves|data\.js\?/)
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],env)
const bell=()=>env.snapshot.tasks.find(t=>t.id==='M03-PIER')
assert.equal(bell().state,'review')
fields.advance.onclick()
assert.equal(bell().state,'active')
fields.advance.onclick()
assert.equal(bell().state,'review')
assert.equal(fields.bell.src,'art/revision.svg')
fields.advance.onclick()
assert.match(fields.progress.innerHTML,/4 \/ 6 closed/)
assert.doesNotMatch(fields.owners.innerHTML,/pier bell/)
assert.match(fields.workflow.innerHTML,/Cleo approved/)
fields.advance.onclick()
assert.equal(fields.collection.hidden,false)
assert.equal(fields.exercise.hidden,true)
assert.equal(env.snapshot.gallery.length,3)
for(const item of env.snapshot.gallery)assert.ok(fs.existsSync(path.join(__dirname,'../docs',item.image)))
env.selectDept('')
fields.restart.onclick()
assert.match(fields.progress.innerHTML,/3 \/ 6 closed/)
assert.equal(env.snapshot.events.length,6)
console.log('PASS | demo handoffs, roadmap, gallery and reset')
