// fetch all notes
async function loadData() {
  const container = document.getElementById('card-container');

  try {
    const response = await fetch('http://localhost:8000/notes/');

    if (!response.ok) {
      throw new Error(`HTTP error! Status: ${response.status}`);
    }

    const data = await response.json();
    if (Array.isArray(data)) {
      container.innerHTML = data.map(note => `
        <article class="card hover-effect note" tabindex="0" role="button" data-id="${note.note_id}">
                <header>
                    <h3>${note.title}</h3>
                </header>
                <span class="line-clamp">
                    ${note.content}
                </span>
        </article>
        `
      ).join('');
    }

  } catch (error) {
    container.outerHTML = `
      <p>Cannot connect to server. Please try again.</p>
      `;
  }

  reloadCount();
}

// reload active note counter text
async function reloadCount() {
  const counterElement = document.getElementById('active-note-counter');

  const data = document.querySelectorAll('.note');

  const count = [...data].filter(note => !note.hasAttribute('archived')).length;

  counterElement.innerHTML = `
    <p>Active Note counted: ${count}</p>
    `;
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
loadData();
