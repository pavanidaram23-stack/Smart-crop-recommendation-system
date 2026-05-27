function updateDistricts(){

let state = document.getElementById("state").value;

let district = document.getElementById("district");

district.innerHTML = "";

let districts = {

"Telangana":[
"Warangal",
"Nizamabad"
],

"Andhra Pradesh":[
"Guntur",
"Anantapur"
],

"Tamil Nadu":[
"Coimbatore"
],

"Karnataka":[
"Mysuru"
],

"Kerala":[
"Thrissur"
],

"Punjab":[
"Ludhiana"
],

"Haryana":[
"Karnal"
],

"Uttar Pradesh":[
"Agra"
]

};

districts[state].forEach(function(d){

let option = document.createElement("option");

option.text = d;

option.value = d;

district.add(option);

});

}