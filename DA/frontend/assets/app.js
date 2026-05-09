const gallery = document.querySelector("#gallery");
const emptyState = document.querySelector("#emptyState");
const searchInput = document.querySelector("#searchInput");
const categoryFilter = document.querySelector("#categoryFilter");

let searchTimer;

function formatDate(value) {
  return new Intl.DateTimeFormat("en-IN", {
    day: "numeric",
    month: "short",
    year: "numeric",
  }).format(new Date(value));
}

function postCard(post) {
  return `
    <article class="shayari-card">
      <img src="${post.image_url}" alt="${post.title}">
      <div class="card-body">
        <h3>${post.title}</h3>
        <div class="meta">
          <span class="pill">${post.category}</span>
          <span class="pill">${post.language}</span>
        </div>
        ${post.description ? `<p class="description">${post.description}</p>` : ""}
        <p class="date">${formatDate(post.created_at)}</p>
      </div>
    </article>
  `;
}

async function loadCategories() {
  const response = await fetch("/api/categories");
  const categories = await response.json();

  categoryFilter.innerHTML = '<option value="">All categories</option>';
  categories.forEach((category) => {
    const option = document.createElement("option");
    option.value = category;
    option.textContent = category;
    categoryFilter.appendChild(option);
  });
}

async function loadPosts() {
  const params = new URLSearchParams();
  const search = searchInput.value.trim();
  const category = categoryFilter.value;

  if (search) params.set("search", search);
  if (category) params.set("category", category);

  const response = await fetch(`/api/posts?${params.toString()}`);
  const posts = await response.json();

  gallery.innerHTML = posts.map(postCard).join("");
  emptyState.hidden = posts.length > 0;
}

searchInput.addEventListener("input", () => {
  window.clearTimeout(searchTimer);
  searchTimer = window.setTimeout(loadPosts, 250);
});

categoryFilter.addEventListener("change", loadPosts);

loadCategories();
loadPosts();
