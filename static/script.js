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


// Main
loadData();
