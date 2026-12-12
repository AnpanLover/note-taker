// testing fetch (will remove later)
async function loadData() {
  const container = document.getElementById('output');

  try {
    const response = await fetch('http://localhost:8000/notes/');

    if (!response.ok) {
      throw new Error(`HTTP error! Status: ${response.status}`);
    }

    const data = await response.json();
    console.log(data);

    if (Array.isArray(data)) {
      container.innerHTML = data.map(item =>`<p id="output" class="text-lg text-green-600 font-bold">Name: ${ item.title } <br> Date: ${ item.date_created }</p>`
      ).join('<br>');
    } else {
      container.innerHTML = `<p id="output" class="text-lg text-green-600 font-bold">Name: ${ data }</p>`
    }

  } catch (error) {
    container.textContent = `Failed to load data: ${error.message}`;
  }
}

// confirm close dialog
const closeConfirm = document.getElementById('close-confirmation');
let targetDialog = null;
let targetForm = null;

// request close
function requestClose(dialog, form) {
  targetDialog = dialog;
  targetForm = form;
  if (formHaveInput(form)) {
    closeConfirm.showModal();
  } else {
    discardNote();
  }
}

document.querySelectorAll('dialog[confirmation]')
  .forEach(dialog => {
    dialog.addEventListener('click', (e) => {
      if (e.target === dialog) {
        const form = dialog.querySelector('form');
        requestClose(dialog, form);
      }
    });
  });

// confirm discard
function discardNote() {
  targetDialog?.close();
  targetDialog = null;
  targetForm?.reset();
  targetForm = null;
  closeConfirm.close();
};

// form have input detection
function formHaveInput(form) {
  return [...form.elements].some(field => {
    if (field.type === "checkbox" || field.type === "radio") {
      return field.checked;
    }

    if (field.type === "button" || field.type === "submit" ||
        field.type === "reset") {
      return false;
    }

    return field.value?.trim() !== "";
  });
}

// Main
