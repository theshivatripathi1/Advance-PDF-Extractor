import os
from paddleocr import PaddleOCR
from pdf2image import convert_from_bytes

ocr = PaddleOCR(
    lang="en",
    use_textline_orientation=False,
    use_doc_orientation_classify=False,
    use_doc_unwarping=False
)


def extract_text_from_pdf_bytes(pdf_bytes: bytes, temp_dir: str) -> str:
    os.makedirs(temp_dir, exist_ok=True)

    images = convert_from_bytes(pdf_bytes, dpi=300)
    all_pages_text = []

    for page_num, image in enumerate(images, start=1):
        img_path = os.path.join(temp_dir, f"page_{page_num}.jpg")
        image.save(img_path, "JPEG")

        prediction_results = ocr.predict(img_path)
        os.remove(img_path)

        text_boxes = []

        for res_obj in prediction_results:
            if not hasattr(res_obj, "json"):
                continue

            res = res_obj.json.get("res", {})
            texts = res.get("rec_texts", [])
            boxes = res.get("dt_polys", [])

            for txt, box in zip(texts, boxes):
                if txt.strip():
                    text_boxes.append({
                        "text": txt.strip(),
                        "x": box[0][0],
                        "y": box[0][1]
                    })

        # Sort reading order
        text_boxes.sort(key=lambda b: (round(b["y"] / 20) * 20, b["x"]))

        lines = []
        current_line = []
        current_y = None

        for b in text_boxes:
            if current_y is None or abs(b["y"] - current_y) <= 15:
                current_line.append(b["text"])
                current_y = b["y"] if current_y is None else current_y
            else:
                lines.append(" ".join(current_line))
                current_line = [b["text"]]
                current_y = b["y"]

        if current_line:
            lines.append(" ".join(current_line))

        all_pages_text.append("\n".join(lines))

    return "\n\n--- PAGE BREAK ---\n\n".join(all_pages_text)
