import { useCallback, useMemo, useState } from "react";

import MathLiveEditor from "./components/MathLiveEditor";
import PDFUploader from "./components/PDFUploader";
import { parsePdf, submitDocument } from "./services/api";

const INITIAL_MESSAGE = "Tải PDF để bắt đầu trích xuất công thức.";

export default function App() {
  const [file, setFile] = useState(null);
  const [parseLoading, setParseLoading] = useState(false);
  const [submitLoading, setSubmitLoading] = useState(false);
  const [statusMessage, setStatusMessage] = useState(INITIAL_MESSAGE);
  const [filePathUrl, setFilePathUrl] = useState("/uploads/unknown.pdf");
  const [formulas, setFormulas] = useState([]);
  const [selectedIndex, setSelectedIndex] = useState(0);
  const [latexContent, setLatexContent] = useState("");

  const selectedFormula = useMemo(() => formulas[selectedIndex], [formulas, selectedIndex]);

  const syncCurrentFormula = useCallback((nextLatex) => {
    setLatexContent(nextLatex);
    setFormulas((prev) =>
      prev.map((item, idx) => (idx === selectedIndex ? { ...item, latex_content: nextLatex } : item))
    );
  }, [selectedIndex]);

  const handleParse = async () => {
    if (!file) {
      setStatusMessage("Bạn chưa chọn file PDF.");
      return;
    }
    setParseLoading(true);
    try {
      const result = await parsePdf(file);
      setFormulas(result.formulas ?? []);
      setSelectedIndex(0);
      const firstLatex = result.formulas?.[0]?.latex_content ?? "";
      setLatexContent(firstLatex);
      setFilePathUrl(`/uploads/${file.name}`);
      setStatusMessage(`Đã parse ${result.formulas?.length ?? 0} công thức từ ${result.file_name}.`);
    } catch (error) {
      const detail = error?.response?.data?.detail ?? error.message;
      setStatusMessage(`Lỗi parse PDF: ${detail}`);
    } finally {
      setParseLoading(false);
    }
  };

  const handleSelectFormula = (index) => {
    setSelectedIndex(index);
    setLatexContent(formulas[index]?.latex_content ?? "");
  };

  const handleSubmit = async () => {
    if (!file || formulas.length === 0) {
      setStatusMessage("Không có dữ liệu công thức để lưu.");
      return;
    }
    setSubmitLoading(true);
    try {
      const response = await submitDocument({
        file_name: file.name,
        file_path_url: filePathUrl,
        status: "Processed",
        formulas: formulas.map((item, index) => ({
          order_index: item.order_index ?? index + 1,
          latex_content: item.latex_content,
          raw_image_path: item.raw_image_path ?? null,
        })),
      });
      setStatusMessage(
        `Đã lưu thành công. Document ID: ${response.document_id}, số công thức: ${response.formula_count}.`
      );
    } catch (error) {
      const detail = error?.response?.data?.detail ?? error.message;
      setStatusMessage(`Lỗi khi submit: ${detail}`);
    } finally {
      setSubmitLoading(false);
    }
  };

  return (
    <main className="mx-auto min-h-screen max-w-6xl p-6">
      <h1 className="mb-6 text-3xl font-bold text-slate-800">Ebook2LateX</h1>

      <PDFUploader onFileChange={setFile} onParse={handleParse} loading={parseLoading} />

      <section className="mt-6 grid gap-4 lg:grid-cols-3">
        <div className="rounded-xl bg-white p-4 shadow">
          <h2 className="mb-3 text-lg font-semibold">2) Danh sách công thức</h2>
          {formulas.length === 0 ? (
            <p className="text-sm text-slate-500">Chưa có dữ liệu.</p>
          ) : (
            <ul className="space-y-2">
              {formulas.map((item, index) => (
                <li key={`${item.order_index}-${index}`}>
                  <button
                    type="button"
                    onClick={() => handleSelectFormula(index)}
                    className={`w-full rounded-md border px-3 py-2 text-left text-sm ${
                      selectedIndex === index
                        ? "border-blue-500 bg-blue-50 text-blue-700"
                        : "border-slate-200 bg-white"
                    }`}
                  >
                    Công thức #{item.order_index}
                  </button>
                </li>
              ))}
            </ul>
          )}
        </div>

        <div className="rounded-xl bg-white p-4 shadow lg:col-span-2">
          <h2 className="mb-3 text-lg font-semibold">3) Đồng bộ LaTeX và MathLive</h2>
          {selectedFormula ? (
            <div className="space-y-3">
              <textarea
                value={latexContent}
                onChange={(event) => syncCurrentFormula(event.target.value)}
                rows={6}
                className="w-full rounded-md border border-slate-300 p-3 font-mono text-sm"
              />
              <MathLiveEditor latex={latexContent} onChange={syncCurrentFormula} />
            </div>
          ) : (
            <p className="text-sm text-slate-500">Chọn hoặc parse công thức trước.</p>
          )}
          <div className="mt-4">
            <button
              type="button"
              disabled={submitLoading}
              onClick={handleSubmit}
              className="rounded-md bg-emerald-600 px-4 py-2 font-medium text-white disabled:bg-slate-400"
            >
              {submitLoading ? "Đang lưu..." : "Submit xuống Database"}
            </button>
          </div>
        </div>
      </section>

      <p className="mt-6 rounded-md bg-slate-900 px-4 py-3 text-sm text-slate-100">{statusMessage}</p>
    </main>
  );
}

