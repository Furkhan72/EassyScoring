
let chart;

async function analyzeEssay() {

const essay = document.getElementById("essayInput").value;

if(essay.trim() === ""){
alert("Please write an essay.");
return;
}

const response = await fetch("/analyze",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({essay})
});

const data = await response.json();

document.getElementById("finalScore").innerHTML =
`${data.score}<span class="text-2xl">/10</span>`;

document.getElementById("scoreLabel").innerText =
data.score >= 8 ? "Excellent" :
data.score >= 5 ? "Good" :
"Needs Improvement";

document.getElementById("wordCount").innerText = data.words;
document.getElementById("avgSent").innerText = data.avg_sentence;
document.getElementById("readability").innerText = data.readability;

document.getElementById("feedbackPanel").classList.remove("hidden");

document.getElementById("feedbackText").innerText = data.feedback;

updateChart(data);
}

function updateChart(data){

const ctx = document.getElementById("analyticsChart");

if(chart){
chart.destroy();
}

chart = new Chart(ctx,{
type:"bar",
data:{
labels:["Words","Sentence Avg","Readability","Score"],
datasets:[{
label:"Essay Analytics",
data:[
data.words,
data.avg_sentence,
data.readability,
data.score
],
borderWidth:1
}]
}
});

}
