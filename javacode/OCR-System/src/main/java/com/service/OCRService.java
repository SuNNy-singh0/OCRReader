package com.service;

import java.io.IOException;

import org.springframework.stereotype.Service;
import org.springframework.web.multipart.MultipartFile;

import net.sourceforge.tess4j.Tesseract;
import net.sourceforge.tess4j.TesseractException;

import org.apache.pdfbox.pdmodel.PDDocument;
import org.apache.pdfbox.rendering.PDFRenderer;

import javax.imageio.ImageIO;
import java.awt.image.BufferedImage;
import java.io.File;

import java.time.LocalDate;
import java.time.format.DateTimeFormatter;
import java.util.regex.Matcher;
import java.util.regex.Pattern;
import com.entity.PdfSaver;
@Service
public class OCRService {
 public PdfSaver extractData(MultipartFile file) throws IOException ,TesseractException{
	 Tesseract tesseract = new Tesseract();
	 tesseract.setDatapath("C:\\Users\\Dell\\AppData\\Local\\Programs\\Tesseract-OCR\\tessdata");
	 tesseract.setLanguage("eng");
	 String text;
	  if (file.getContentType() != null && file.getContentType().equals("application/pdf")) {
          PDDocument document = PDDocument.load(file.getInputStream());
          PDFRenderer pdfRenderer = new PDFRenderer(document);
          StringBuilder out = new StringBuilder();
          for (int page = 0; page < document.getNumberOfPages(); ++page) {
              BufferedImage bim = pdfRenderer.renderImageWithDPI(page, 300);
              out.append(tesseract.doOCR(bim));
          }
          text = out.toString();
          document.close();
      } else {
           File convFile = new File(System.getProperty("java.io.tmpdir") + "/" + file.getOriginalFilename());
           file.transferTo(convFile);
           text = tesseract.doOCR(convFile);
      }
	  return parseText(text);
	  
 }
 private PdfSaver parseText(String text) {
	 PdfSaver po = new PdfSaver();
	 System.out.println("OCR Extracted Text:\n" + text);
	 Pattern poNumberPattern = Pattern.compile("PO\\s*No\\s*:?\\s*\\n?\\s*([A-Z0-9-]+)", Pattern.CASE_INSENSITIVE);
     Matcher poNumberMatcher = poNumberPattern.matcher(text);
     if (poNumberMatcher.find()) {
    	 System.out.println("PO Number matched: " + poNumberMatcher.group(1));
         po.setOrdernumber(poNumberMatcher.group(1));
     }
     else {
         System.out.println("PO Number not found!");
     }
     Pattern datePattern = Pattern.compile("PO\\s*Date\\s*:?\\s*\\n?\\s*([A-Za-z]{3,9}\\s+\\d{1,2},\\s+\\d{4})", Pattern.CASE_INSENSITIVE);
     Matcher dateMatcher = datePattern.matcher(text);
     if (dateMatcher.find()) {
    	 System.out.println("PO Date matched: " + dateMatcher.group(1));
         DateTimeFormatter formatter = DateTimeFormatter.ofPattern("MMM d, yyyy");
         po.setOrderDate(LocalDate.parse(dateMatcher.group(1).trim(), formatter));
     }
     else {
         System.out.println("PO Date not found!");
     }
     Pattern totalPattern = Pattern.compile("Grand Total \\(INR\\)\\s*\\$?([\\d,]+\\.\\d{2})");
     Matcher totalMatcher = totalPattern.matcher(text);
     if (totalMatcher.find()) {
         String totalStr = totalMatcher.group(1).replace(",", "");
         po.setAmount(Double.parseDouble(totalStr));
     }
     return po;
 }
}
