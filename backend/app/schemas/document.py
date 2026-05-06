from pydantic import BaseModel, ConfigDict, Field


class ParseFormulaItem(BaseModel):
    order_index: int
    latex_content: str
    raw_image_path: str | None = None


class ParsePDFResponse(BaseModel):
    file_name: str
    formulas: list[ParseFormulaItem]


class DocumentFormulaPayload(BaseModel):
    order_index: int
    latex_content: str = Field(min_length=1)
    raw_image_path: str | None = None


class DocumentSubmitRequest(BaseModel):
    username_email: str = Field(default="demo@ebook2latex.local")
    full_name: str = Field(default="Demo User")
    file_name: str
    file_path_url: str
    status: str = Field(default="Processed")
    formulas: list[DocumentFormulaPayload] = Field(default_factory=list)


class DocumentCreateResponse(BaseModel):
    document_id: str
    formula_count: int
    status: str


class DocumentListItem(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    file_name: str
    file_path_url: str
    status: str

