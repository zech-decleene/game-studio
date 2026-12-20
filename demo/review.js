const pier = snapshot.tasks.find(t=>t.id==='M03-PIER');
const row = snapshot.roadmap.steps.flatMap(s=>s.rows).find(t=>t.id===pier.id);
const originalNote = pier.note;
const originalNext = snapshot.next;
const historySeed = snapshot.tasks.map((t,i)=>({
 time:'Day 3 · 10:'+String(i*5).padStart(2,'0'), id:t.id, state:t.state,
 who:t.state==='review'?t.reviewer:t.owner, note:t.note
}));
const stages = [
 ['review',originalNote,'Cleo spots a mismatch. Ask Petra to reuse the lighthouse’s cream paint, red band and dark roof. Watch the handoff change below.','Request revision'],
 ['active','Reworking the frame and paint to match the lighthouse.','The task is back with Petra. Look for her assignment under Open work, then bring her revised concept back to Cleo.','Show revision'],
 ['review','Reused the harbor palette and added a worn rope pull.','Compare the red stripe and roof silhouette. Cleo can now close the art task. The crossing still needs a playtest.','Approve concept'],
 ['done','Cleo approved the revised bell against the harbor reference.','Four of six tasks are closed. Explore the Art tab to compare both concepts or check the roadmap for the playtest goal.','Compare in Art']
];
let stage=0;
function reviewBell(index){
 stage=index;
 const [state,note,story,label]=stages[index];
 Object.assign(pier,{state,note});
 Object.assign(row,{state,note});
 snapshot.next=[originalNext,'Petra will reuse the lighthouse palette and keep the rope clear of the frame.','Check the bell silhouette and red band against the lighthouse.',originalNext][index];
 snapshot.events=historySeed.concat(stages.slice(1,index+1).map(([state,note],i)=>({
   time:'Day 3 · 11:'+String(i*10).padStart(2,'0'),id:pier.id,state,note,who:state==='active'?pier.owner:pier.reviewer
 })));
 $('bell').src=index<2?'art/first.svg':'art/revision.svg';
 $('bell').alt=index<2?'Violet metal pier bell':'Repainted cream bell with a red stripe and dark roof';
 $('version').textContent=['First pass','Revision requested','Revised concept','Approved concept'][index];
 $('story').textContent=story;
 $('advance').textContent=label;
 $('restart').hidden=!index;
 draw();
}
$('advance').onclick=()=>{if(stage===3){genre='';selectDept('Art')}else reviewBell(stage+1)};
$('restart').onclick=()=>reviewBell(0);
reviewBell(0);
