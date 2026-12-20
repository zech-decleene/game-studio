// Exercise the published dashboard without a browser or Node dependencies.
const assert = require('node:assert/strict')
const fs = require('node:fs')
const vm = require('node:vm')
const path = require('node:path')
const fields = {}
const document = {
  getElementById(id) {
    return fields[id] ??= {value:'', options:[''], add(o){this.options.push(o)},
      scrollIntoView(){}, children:Array.from({length:32},()=>({focus(){}}))}
  }
}
const env = {document,Option:class {}, setInterval(){}}
env.window=env
for (const file of ['index.html','data.js']) {
  let js = fs.readFileSync(path.join(__dirname,'../Dashboard',file),'utf8')
  if (file.endsWith('html')) js=js.split('<script>')[1].split('</script>')[0]
  vm.runInNewContext(js,env)
}
assert.equal(env.snapshot.people.length,27)

const data = env.snapshot
assert.equal(data.tasks.length,0)
assert.equal(data.events.length,0)
assert.equal(data.gallery.length,0)
assert.equal(data.activity.length,0)
assert.equal(fields.setup.hidden,false)
assert.match(fields.progress.innerHTML,/No tasks assigned/)
const task={id:'M01-TEST',state:'review',owner:'Kit',reviewer:'Vera',
  goal:'Try the level',key:'test',note:'Ready',needs:[],check:'Finish'}
data.tasks=[task]
data.roadmap={project:'Demo',current:'M01',outcome:'Finish',steps:[
  {id:'M01',title:'Level',goal:'Play',check:'Exit',origin:'Current board',rows:[task]},
  {id:'M02',title:'Music',goal:'Listen',check:'Hear music',origin:'Proposed',rows:[]}
]}
data.gallery=[{title:'Room',category:'Scenes',credit:'Art',image:'crew0.png',files:{}}]
env.draw()
assert.equal(fields.setup.hidden,true)
assert.match(fields.owners.innerHTML,/Awaiting Vera/)
fields.jump.onclick()
assert.equal(fields.road.hidden,false)
assert.match(fields.workflow.innerHTML,/Try the level/)
fields.rail.onclick({target:{closest:()=>({dataset:{step:1}})}})
assert.equal(fields.plan.hidden,false)
assert.match(fields.plan.innerHTML,/Hear music/)
fields.owners.onclick({target:{closest:()=>({dataset:{task:0}})}})
assert.match(fields.roster.innerHTML,/Kit/)
assert.match(fields.roster.innerHTML,/Vera/)
assert.equal(fields.team.hidden,false)
env.selectDept('Art')
assert.match(fields.pieces.innerHTML,/Room/)
env.selectDept('')
assert.equal(fields.overview.hidden,false)
console.log('PASS | clean template, 27 roles, assignments, roadmap, team and gallery')
