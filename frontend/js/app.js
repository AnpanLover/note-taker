// url to fetch
const urlBase = "http://localhost:8000/";
const urlNotes = urlBase + "notes/";

let allNotes = [];
let currentNoteId = null;

// fetch all notes
async function startApp() {
  try {
    const filterValue = getFilterValue();
    const response = await fetch(urlNotes + queryCreate(filterValue));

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
  const container = document.getElementById("card-container");

  if (Array.isArray(allNotes)) {
    container.innerHTML = allNotes
      .map(
        (note) => `
      <article class="card hover-effect note vstack justify-between" tabindex="0" role="button" data-id="${note.note_id}" ${note.archived ? 'archived' : ''} ${note.pinned ? 'pinned' : ''}>
        <span class="material-symbols-outlined bigger pin-icon">
        keep
        </span>
        <div>
            <header class="line-title">
              <h4>${note.title ?? ""}</h4>
            </header>
            <main class="line-content">
              ${note.content ?? ""}
            </main>
        </div>
        <footer style="margin-bottom: -0.5rem;">
            <p class="text-lighter">Edited: ${turnDatetimeIntoDate(note.last_edited)} </p>
        </footer>
      </article>
      `,
    )
      .join("");
  }
}

// turn datetime into date, ex: 5 Dec 2026, 22 Jan 2027
function turnDatetimeIntoDate(datetime) {
  return new Date(datetime).toLocaleDateString('en-GB', {
    day: 'numeric',
    month: 'short',
    year: 'numeric'
  })
}

const filterForm = document.getElementById('filter-popover')

// get filter's value
function getFilterValue() {
  // array type that contain value based on form's value checked
  const formValue = new FormData(filterForm).getAll("hide");
  return formValue;
}
// detect change and reloaded for filter
filterForm.addEventListener("change", () => setTimeout(detectChange, 67));
filterForm.addEventListener("reset", () => setTimeout(detectChange, 67));

function detectChange() {
  startApp();
}

// return query search for backend
function queryCreate(filterValue) {
  // filter Query
  const archived = filterValue.includes("archived") ? "hide_archived=1&" : '';
  const pinned = filterValue.includes("pinned") ? "hide_pinned=1&" : '';
  const regular = filterValue.includes("regular") ? "hide_regular=1&" : '';
  return `?${archived}${pinned}${regular}`;
}

// reload active note counter text
async function reloadCount() {
  const counterElement = document.getElementById("active-note-counter");

  const data = document.querySelectorAll(".note");

  const count = [...data].filter(
    (note) => !note.hasAttribute("archived"),
  ).length;

  counterElement.innerHTML = `
    <p>Active Note counted: ${count}</p>
    `;
}

// confirm close dialog
const closeConfirm = document.getElementById("closeConfirmation");
let targetDialog = null;
let targetForm = null;
let ogTargetFormValues = null;
const deleteConfirm = document.getElementById("deleteConfirmation");

function showModalNote(dialog, form) {
  targetDialog = dialog;
  targetForm = form;
  ogTargetFormValues = Object.values(
    getFormValueForNoteAsObject(targetForm),
  ).map((el) => el);
  dialog.showModal();
}

// request close
function requestClose(ignored = false) {
  // check if any value has been changed (title, content, archive, pin)
  const checkChanged = Object.values(
    getFormValueForNoteAsObject(targetForm),
  ).some((el, index) => el !== ogTargetFormValues[index]);
  if (checkChanged && ignored == false) {
    closeConfirm.showModal();
  } else {
    discardNote();
  }
}

// Modal: close confirm trigger
document.querySelectorAll("dialog[confirmation]").forEach((dialog) => {
  // tap outside way
  dialog.addEventListener("click", (e) => {
    if (e.target === dialog) {
      requestClose();
    }
  });

  // esc way
  dialog.addEventListener("cancel", (e) => {
    e.preventDefault();
    requestClose();
  });
});

// confirm discard
function discardNote() {
  targetDialog?.close();
  targetDialog = null;
  targetForm?.reset();
  targetForm = null;
  ogTargetFormValues = null;
  currentNoteId = null;
  closeConfirm.close();
}

// inspecting note in home page
document.querySelector("#card-container").addEventListener("click", (e) => {
  const cardClicked = e.target.closest(".note");
  if (cardClicked == null) {
    return;
  }
  const noteId = Number(cardClicked.dataset.id);
  const noteSelected = allNotes.find((n) => n.note_id === noteId);
  if (noteSelected == null) {
    return;
  }
  currentNoteId = noteId;

  // show the inspecting modal
  const form = document.getElementById("inspectNoteForm");
  const dialog = document.getElementById("inspectNoteDialog");

  form.querySelector(".title-input").value = noteSelected.title;
  form.querySelector(".content-input").value = noteSelected.content;

  // pin button check
  const pinButton = form.querySelector(".pin-toggle");
  noteSelected.pinned == true
    ? pinButton.classList.add("active")
    : pinButton.classList.remove("active");
  // archive button check
  const archiveButton = form.querySelector(".archive-toggle");
  noteSelected.archived == true
    ? archiveButton.classList.add("active")
    : archiveButton.classList.remove("active");

  showModalNote(dialog, form);
});

// save button
// "method" available value: POST | PATCH
async function saveButton(method) {
  const formValue = getFormValueForNoteAsObject(targetForm);
  // Cant type none or more than 100
  if (formValue.title == "") {
    ot.toast("Title can't be empty, write something.", "Save failed", {
      variant: "danger",
    });
    return;
  }
  try {
    let response;

    switch (method) {
      case "POST":
        response = await fetch(urlNotes, {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            title: formValue.title,
            content: formValue.content,
            pinned: formValue.pinned,
            archived: formValue.archived,
          }),
        });

        ot.toast("Your note is created successfully.", "Note created", {
          variant: "info",
        });
        break;
      case "PATCH":
        response = await fetch(urlNotes + currentNoteId, {
          method: "PATCH",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            title: formValue.title,
            content: formValue.content,
            pinned: formValue.pinned,
            archived: formValue.archived,
          }),
        });

        ot.toast("Your note is saved successfully.", "Note saved", {
          variant: "info",
        });
        break;
    }

    if (!response.ok) {
      throw new Error(`HTTP error! Status: ${response.status}`);
    }

    requestClose(true);
    startApp();
  } catch {
    console.log("Cannot connect to server.");
  }
}

// request delete
function requestDelete() {
  deleteConfirm.showModal();
}

// confirm delete
async function deleteNote() {
  try {
    const response = await fetch(urlNotes + currentNoteId, {
      method: "DELETE",
    });

    if (!response.ok) {
      throw new Error(`HTTP error! Status: ${response.status}`);
    }

    ot.toast("Your note is deleted successfully.", "Note deleted", {
      variant: "info",
    });
    deleteConfirm.close();
    requestClose(true);
    startApp();
  } catch {
    console.log("Cannot connect to server.");
  }
}

function toggle(button) {
  button.classList.toggle("active");
}

function getFormValueForNoteAsObject(form) {
  // title and content
  const elements = {
    title: form.querySelector(".title-input").value,
    content: form.querySelector(".content-input").value,
  };
  // pin button check
  elements.pinned =
    form.querySelector(".pin-toggle")?.classList.contains("active") ?? false;

  // archive button check
  elements.archived =
    form.querySelector(".archive-toggle")?.classList.contains("active") ??
    false;

  return elements;
}

// start
startApp();
