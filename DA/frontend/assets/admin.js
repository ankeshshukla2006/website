const uploadForm = document.querySelector("#uploadForm");
const imageInput = document.querySelector("#imageInput");
const previewImage = document.querySelector("#previewImage");
const formMessage = document.querySelector("#formMessage");
const adminPosts = document.querySelector("#adminPosts");

function setMessage(text, type = "") {
  formMessage.textContent = text;
  formMessage.className = `form-message ${type}`;
}

function adminPostItem(post) {
  return `
    <article class="admin-item">
      <img src="${post.image_url}" alt="${post.title}">
      <div>
        <h3>${post.title}</h3>
        <p>${post.category} • ${post.language}</p>
      </div>
      <button class="danger-button" data-delete-id="${post.id}" type="button">Delete</button>
    </article>
  `;
}

async function loadAdminPosts() {
  const response = await fetch("/api/posts");
  const posts = await response.json();
  adminPosts.innerHTML = posts.length
    ? posts.map(adminPostItem).join("")
    : '<p class="empty-state">No posts uploaded yet.</p>';
}

imageInput.addEventListener("change", () => {
  const file = imageInput.files[0];
  if (!file) {
    previewImage.hidden = true;
    previewImage.removeAttribute("src");
    return;
  }

  previewImage.src = URL.createObjectURL(file);
  previewImage.hidden = false;
});

uploadForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  setMessage("Uploading...");

  const formData = new FormData(uploadForm);
  const response = await fetch("/api/posts", {
    method: "POST",
    body: formData,
  });

  const result = await response.json();

  if (!response.ok) {
    setMessage(result.error || "Upload failed.", "error");
    return;
  }

  uploadForm.reset();
  previewImage.hidden = true;
  previewImage.removeAttribute("src");
  setMessage("Shayari uploaded successfully.", "success");
  loadAdminPosts();
});

adminPosts.addEventListener("click", async (event) => {
  const button = event.target.closest("[data-delete-id]");
  if (!button) return;

  const id = button.dataset.deleteId;
  const confirmed = window.confirm("Delete this shayari post?");
  if (!confirmed) return;

  const response = await fetch(`/api/posts/${id}`, {
    method: "DELETE",
  });

  if (response.ok) {
    loadAdminPosts();
  }
});

loadAdminPosts();
