import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000/api/v1",
});

export async function parsePdf(file) {
  const formData = new FormData();
  formData.append("file", file);
  const { data } = await api.post("/parse/pdf", formData, {
    headers: { "Content-Type": "multipart/form-data" },
  });
  return data;
}

export async function submitDocument(payload) {
  const { data } = await api.post("/documents/submit", payload);
  return data;
}

export async function listDocuments() {
  const { data } = await api.get("/documents");
  return data;
}

