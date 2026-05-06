import uuid

from sqlalchemy import select

from app.core.database import SessionLocal
from app.models import Document, FormulaEntry, Log, User


def seed_data() -> None:
    db = SessionLocal()
    try:
        existing_user = db.execute(
            select(User).where(User.username_email == "teo@dalat.edu.vn")
        ).scalar_one_or_none()
        if existing_user is not None:
            print("Da co du lieu mau, bo qua seeding.")
            return

        test_user = User(
            user_id=uuid.uuid4(),
            username_email="teo@dalat.edu.vn",
            password_hash="hashed_password_here",
            full_name="Le Van Teo",
            role="Admin",
        )
        db.add(test_user)
        db.flush()

        test_doc = Document(
            id=uuid.uuid4(),
            user_id=test_user.user_id,
            file_name="Giao_trinh_Toan_12.pdf",
            file_path_url="/uploads/toan12.pdf",
            status="Processed",
        )
        db.add(test_doc)
        db.flush()

        formula = FormulaEntry(
            id=uuid.uuid4(),
            document_id=test_doc.id,
            latex_content=r"\frac{-b \pm \sqrt{b^2 - 4ac}}{2a}",
            order_index=1,
            raw_image_path="/uploads/formula_1.png",
        )
        db.add(formula)
        db.flush()

        log = Log(
            log_id=uuid.uuid4(),
            formula_id=formula.id,
            processing_time_ms=230,
            confidence_score=0.96,
            error_type=None,
            error_message=None,
            environment_info={"runtime": "local-dev"},
        )
        db.add(log)
        db.commit()
        print("Tao du lieu mau thanh cong.")
    except Exception as exc:
        db.rollback()
        raise RuntimeError(f"Seeding that bai: {exc}") from exc
    finally:
        db.close()


if __name__ == "__main__":
    seed_data()

