import fitz


class PDFParser:

    @staticmethod
    def parse(pdf_path: str):

        document = fitz.open(pdf_path)

        pages = []

        for page_number, page in enumerate(document):

            pages.append(
                {
                    "page": page_number + 1,
                    "text": page.get_text(),
                    "width": page.rect.width,
                    "height": page.rect.height,
                }
            )

        document.close()

        return {
            "page_count": len(pages),
            "pages": pages,
        }