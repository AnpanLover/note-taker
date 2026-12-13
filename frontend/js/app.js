let allNotes = [];
let currentNoteId = null;

// fetch all notes
async function startApp() {

  try {
    const response = await fetch('http://localhost:8000/notes/');

    if (!response.ok) {
      throw new Error(`HTTP error! Status: ${response.status}`);
    }

    const data = await response.json();
    allNotes = data;
    displayAllNotes();
    reloadCount();

  } catch {
    console.log("Cannot connect to server.");
  }

}

// display all notes received
async function displayAllNotes() {
  const container = document.getElementById('card-container');

  if (Array.isArray(allNotes)) {
    container.innerHTML = allNotes.map(note => `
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
let ogTargetFormValues = null;

function showModalNote(dialog, form) {
  ogTargetFormValues = [...form.elements].map(el => el.value);
  dialog.showModal();
}

// request close
function requestClose(dialog, form) {
  targetDialog = dialog;
  targetForm = form;
  if (formChangedInput(form)) {
    closeConfirm.showModal();
  } else {
    discardNote();
  }
}

// Modal: close when tap outside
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
  ogTargetFormValues = null;
  closeConfirm.close();
};

// form input changed detection
function formChangedInput(form) {
  return [...form.elements].some((el, index) => el.value !== ogTargetFormValues[index]
  );
}

// inspecting note in home page
document.querySelector('#card-container')
  .addEventListener('click', (e) => {
    const cardClicked = e.target.closest('.note');
    if (cardClicked == null) {
      return;
    }
    const noteId = Number(cardClicked.dataset.id);
    const noteSelected = allNotes.find(n => n.note_id === noteId);
    if (noteSelected == null) {
      return;
    }

    // show the inspecting modal
    const form = document.getElementById('inspectNoteForm');
    const dialog = document.getElementById('inspectNoteDialog');

    form.querySelector('.title-input').value = noteSelected.title;
    form.querySelector('.content-input').value = noteSelected.content;
    showModalNote(dialog, form);
  });


// start
startApp();
