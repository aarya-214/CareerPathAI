document.addEventListener(
"DOMContentLoaded",
function () {

const steps =
document.querySelectorAll(
".form-step"
);

const nextButton =
document.getElementById(
"nextButton"
);

const previousButton =
document.getElementById(
"previousButton"
);

const submitButton =
document.getElementById(
"submitButton"
);

let currentStep = 0;


function showStep() {

steps.forEach(
function (step, index) {

step.classList.remove(
"active"
);

if (
index === currentStep
) {

step.classList.add(
"active"
);

}

}
);


const percentage =
(
(currentStep + 1) / 4
) * 100;


const progressFill =
document.getElementById(
"progressFill"
);

if (progressFill) {

progressFill.style.width =
percentage + "%";

}


const stepText =
document.getElementById(
"stepText"
);

if (stepText) {

stepText.innerText =
"Step "
+
(currentStep + 1)
+
" of 4";

}


const progressPercent =
document.getElementById(
"progressPercent"
);

if (progressPercent) {

progressPercent.innerText =
percentage + "%";

}


if (
previousButton
) {

previousButton.style.display =
currentStep === 0
?
"none"
:
"block";

}


if (
nextButton
) {

nextButton.style.display =
currentStep === 3
?
"none"
:
"block";

}


if (
submitButton
) {

submitButton.style.display =
currentStep === 3
?
"block"
:
"none";

}

}


if (nextButton) {

nextButton.addEventListener(
"click",
function () {

const inputs =
steps[
currentStep
].querySelectorAll(
"input, select"
);

let valid = true;

inputs.forEach(
function (input) {

if (
!input.checkValidity()
) {

input.reportValidity();

valid = false;

}

}
);

if (
valid
&&
currentStep < 3
) {

currentStep++;

showStep();

}

}
);

}


if (
previousButton
) {

previousButton.addEventListener(
"click",
function () {

if (
currentStep > 0
) {

currentStep--;

showStep();

}

}
);

}


const form =
document.getElementById(
"careerForm"
);

if (form) {

form.addEventListener(
"submit",
function () {

const loading =
document.getElementById(
"loadingScreen"
);

if (loading) {

loading.style.display =
"flex";

}

}
);

}


showStep();

}
);