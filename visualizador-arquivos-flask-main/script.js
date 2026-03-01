async function loadFiles() {
    try {
        const res = await fetch("/api/list");
        const files = await res.json();

        const filter = document.getElementById("filter").value;
        const list = document.getElementById("fileList");
        list.innerHTML = "";

        files.forEach(file => {
            if (filter === "all" ||
                file.extension === filter ||
                (filter === "image" && [".png",".jpg",".jpeg",".gif"].includes(file.extension))
            ) {
                const li = document.createElement("li");
                li.textContent = file.name + " (" + file.size + " bytes)";
                li.onclick = () => openFileGet(file.name);
                list.appendChild(li);
            }
        });

    } catch (error) {
        showMessage("Erro ao carregar arquivos.");
    }
}

function openFileGet(filename) {
    const viewer = document.getElementById("viewer");
    const ext = filename.split(".").pop().toLowerCase();

    if (ext === "txt") {
        fetch("/api/file/" + filename)
            .then(res => res.text())
            .then(text => {
                viewer.innerHTML = "<pre>" + text + "</pre>";
            });
    }
    else if (ext === "pdf") {
        viewer.innerHTML = `<iframe src="/api/file/${filename}" width="600" height="400"></iframe>`;
    }
    else {
        viewer.innerHTML = `<img src="/api/file/${filename}" width="400">`;
    }
}

async function openFilePost() {
    const filename = document.getElementById("fileInput").value;

    try {
        const res = await fetch("/api/open", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({filename})
        });

        if (!res.ok) throw new Error();

        openFileGet(filename);

    } catch {
        showMessage("Arquivo não encontrado ou inválido.");
    }
}

function showMessage(msg) {
    document.getElementById("message").textContent = msg;
}
