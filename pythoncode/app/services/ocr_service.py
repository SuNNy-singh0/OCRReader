import pytesseract
from PIL import Image
import fitz  # PyMuPDF
import io
import re
from datetime import datetime
from app.models.pdf_model import PdfSaver
from fastapi import UploadFile
import tempfile
import os

class OCRService:
    def __init__(self):
        # Set the same tessdata path as your Java code
        pytesseract.pytesseract.tesseract_cmd = r'C:\Users\Dell\AppData\Local\Programs\Tesseract-OCR\tesseract.exe'
        
        # Set tessdata path (equivalent to tesseract.setDatapath() in Java)
        os.environ['TESSDATA_PREFIX'] = r'C:\Users\Dell\AppData\Local\Programs\Tesseract-OCR\tessdata'
    
    async def extract_data(self, file: UploadFile) -> PdfSaver:
        content = await file.read()
        
        # Mirror the exact same logic as Java
        if file.content_type is not None and file.content_type == "application/pdf":
            text = await self._extract_from_pdf(content)
        else:
            text = await self._extract_from_image(content, file.filename)
        
        return self._parse_text(text)
    
    async def _extract_from_pdf(self, content: bytes) -> str:
        """Extract text from PDF - mirrors Java PDFRenderer logic"""
        text_parts = []
        pdf_document = fitz.open(stream=content, filetype="pdf")
        
        for page_num in range(pdf_document.page_count):
            page = pdf_document[page_num]
            # Convert page to image with 300 DPI (same as Java renderImageWithDPI(page, 300))
            pix = page.get_pixmap(matrix=fitz.Matrix(300/72, 300/72))  # 300 DPI
            img_data = pix.tobytes("png")
            
            # Convert to PIL Image for OCR
            image = Image.open(io.BytesIO(img_data))
            
            # OCR the image with English language (same as tesseract.setLanguage("eng"))
            page_text = pytesseract.image_to_string(image, lang='eng', config='--tessdata-dir "C:\\Users\\Dell\\AppData\\Local\\Programs\\Tesseract-OCR\\tessdata"')
            text_parts.append(page_text)
        
        pdf_document.close()
        return ''.join(text_parts)  # Using ''.join() instead of '\n'.join() to match StringBuilder behavior
    
    async def _extract_from_image(self, content: bytes, filename: str) -> str:
        """Extract text from image - mirrors Java file handling"""
        # Create temporary file (mirrors Java's System.getProperty("java.io.tmpdir"))
        temp_dir = tempfile.gettempdir()
        temp_file_path = os.path.join(temp_dir, filename)
        
        try:
            # Write file to temp directory (mirrors file.transferTo(convFile))
            with open(temp_file_path, 'wb') as temp_file:
                temp_file.write(content)
            
            # OCR the file with English language
            text = pytesseract.image_to_string(
                temp_file_path, 
                lang='eng',
                config='--tessdata-dir "C:\\Users\\Dell\\AppData\\Local\\Programs\\Tesseract-OCR\\tessdata"'
            )
            return text
        finally:
            # Clean up temporary file
            if os.path.exists(temp_file_path):
                os.unlink(temp_file_path)
    
    def _parse_text(self, text: str) -> PdfSaver:
        """Parse text - exactly the same logic as your Java parseText method"""
        pdf_saver = PdfSaver()
        print(f"OCR Extracted Text:\n{text}")
        
        # Extract PO Number (same regex as Java)
        po_number_pattern = re.compile(r"PO\s*No\s*:?\s*\n?\s*([A-Z0-9-]+)", re.IGNORECASE)
        po_number_match = po_number_pattern.search(text)
        if po_number_match:
            print(f"PO Number matched: {po_number_match.group(1)}")
            pdf_saver.ordernumber = po_number_match.group(1)
        else:
            print("PO Number not found!")
        
        # Extract PO Date (same regex as Java)
        date_pattern = re.compile(r"PO\s*Date\s*:?\s*\n?\s*([A-Za-z]{3,9}\s+\d{1,2},\s+\d{4})", re.IGNORECASE)
        date_match = date_pattern.search(text)
        if date_match:
            print(f"PO Date matched: {date_match.group(1)}")
            try:
                date_str = date_match.group(1).strip()
                # Parse date the same way as Java DateTimeFormatter.ofPattern("MMM d, yyyy")
                parsed_date = datetime.strptime(date_str, "%b %d, %Y").date()
                pdf_saver.orderdate = parsed_date
            except ValueError as e:
                print(f"Date parsing error: {e}")
        else:
            print("PO Date not found!")
        
        # Extract Amount (same regex as Java)
        total_pattern = re.compile(r"Grand Total \(INR\)\s*\$?([\d,]+\.\d{2})")
        total_match = total_pattern.search(text)
        if total_match:
            total_str = total_match.group(1).replace(",", "")
            pdf_saver.amount = float(total_str)
        
        return pdf_saver
