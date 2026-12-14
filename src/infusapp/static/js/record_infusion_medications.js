console.log("JS loaded ✔");
console.log("input:", document.getElementById("patient_name_input"));
console.log("verified area:", document.getElementById("patient_verified_area"));
console.log("jQuery:", typeof window.$);

// HTML Constants
const patient_name_input = document.getElementById("patient_name_input");
const patient_verified_area = document.getElementById("patient_verified_area");
const verified_patient_name_text = document.getElementById(
  "verified_patient_name_text",
);
const verified_patient_id_text = document.getElementById(
  "verified_patient_id_text",
);
const patient_error_message = document.getElementById("patient_error_message");
const edit_patient_button = document.getElementById("edit_patient_button");
const register_patient_button = document.getElementById(
  "register_patient_button",
);
const medi_name_input = document.getElementById("mediname_input");
const search_mediname_button = document.getElementById(
  "search_mediname_button",
);
const mediname_list_area = document.getElementById("mediname_list_area");
const mediname_error_message = document.getElementById(
  "mediname_error_message",
);

// Event Listener
patient_name_input.addEventListener("change", function () {
  // $.ajax({}) = Asynchronous HTTP Request
  $.ajax({
    url: "/patient_input",
    type: "POST",
    dataType: "json",
    data: { patient_input: patient_name_input.value },
    success: function (response) {
      patient_error_message.style.display = "none";
      patient_error_message.textContent = "";
      patient_name_input.disabled = true;
      patient_verified_area.style.display = "block";
      register_patient_button.style.display = "none";
      verified_patient_id_text.textContent = response.patient_id;
      verified_patient_name_text.textContent = response.patient_name;
    },
    error: function (xhr) {
      patient_error_message.style.display = "inline";
      patient_verified_area.style.display = "none";
      patient_error_message.textContent = xhr.responseJSON?.error;
      if (xhr.responseJSON?.error === "Patient is not registered") {
        register_patient_button.style.display = "inline";
      } else {
        register_patient_button.style.display = "none";
      }
    },
  });
});

edit_patient_button.addEventListener("click", function () {
  $.ajax({
    url: "/clear_patient",
    type: "POST",
    dataType: "json",
    success: function () {
      patient_name_input.disabled = false;
      patient_verified_area.style.display = "none";
      patient_name_input.value = "";
    },
  });
});

register_patient_button.addEventListener("click", function () {
  $.ajax({
    url: "/register_patient",
    type: "POST",
    dataType: "json",
    data: { patient_name: patient_name_input.value },
    success: function (response) {
      patient_error_message.textContent = "";
      patient_error_message.style.display = "none";
      register_patient_button.style.display = "none";
      patient_name_input.disabled = true;
      patient_verified_area.style.display = "block";
      verified_patient_id_text.textContent = response.patient_id;
      verified_patient_name_text.textContent = response.patient_name;
    },
    error: function (xhr) {
      patient_error_message.style.display = "inline";
      patient_error_message.textContent = xhr.responseJSON?.error;
      register_patient_button.style.display = "none";
    },
  });
});

search_mediname_button.addEventListener("click", function () {
  $.ajax({
    url: "/medi_input",
    type: "POST",
    dataType: "json",
    data: { medi_input: medi_name_input.value },
    success: function (response) {
      mediname_list_area.style.display = "block";
      mediname_error_message.style.display = "none";
      medi_name_input.disabled = true;
      const mediList = response.result;
      let html = "<br>Choose one Medication Name:<br>";
      mediList.forEach((medi_name, i) => {
        const nr = i + 1;
        html += `
        <br><button type="button" data-medi-name="${medi_name}">${nr}. ${medi_name}</button><br>
        `;
      });
      mediname_list_area.innerHTML = html;
    },
    error: function (xhr) {
      mediname_error_message.style.display = "inline";
      mediname_error_message.textContent = xhr.responseJSON?.error;
    },
  });
});

mediname_list_area.addEventListener("click", function (event) {
  const chosenMediName = event.target.dataset.mediName;
  // time for $.ajax -> need new "/..." function
});
