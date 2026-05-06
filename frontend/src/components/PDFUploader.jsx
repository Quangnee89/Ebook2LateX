export default function PDFUploader({ onFileChange, onParse, loading }) {
  return (
    <div className="rounded-xl bg-white p-4 shadow">
      <h2 className="mb-3 text-lg font-semibold">1) Tải PDF</h2>
      <div className="flex flex-col gap-3 md:flex-row">
        <input
          type="file"
          accept="application/pdf"
          onChange={(event) => onFileChange(event.target.files?.[0] ?? null)}
          className="w-full rounded-md border border-slate-300 bg-white p-2"
        />
        <button
          type="button"
          disabled={loading}
          onClick={onParse}
          className="rounded-md bg-blue-600 px-4 py-2 font-medium text-white disabled:bg-slate-400"
        >
          {loading ? "Đang xử lý..." : "Parse PDF"}
        </button>
      </div>
    </div>
  );
}

