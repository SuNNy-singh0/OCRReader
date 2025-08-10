package com.controller;

import java.time.LocalDate;
import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.CrossOrigin;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.multipart.MultipartFile;

import com.entity.PdfSaver;
import com.service.OCRService;
import com.service.PdfService;

@RestController
@CrossOrigin(origins = "http://localhost:5173") 
public class PdfController {
@Autowired
private PdfService pdf;
@Autowired
private OCRService ocr;

@PostMapping("/upload")
public ResponseEntity<PdfSaver> uploadfile(@RequestParam("file") MultipartFile file){
	try {
		PdfSaver extractdate = ocr.extractData(file);
		PdfSaver saveorder = pdf.saveorder(extractdate);
		return new ResponseEntity<>(saveorder,HttpStatus.OK);
	}
	catch(Exception e) {
		e.printStackTrace();
		return new ResponseEntity<>(null,HttpStatus.INTERNAL_SERVER_ERROR);
	}
}
@GetMapping("/getorder")
public ResponseEntity<List<PdfSaver>> getorder(){
	return ResponseEntity.ok(pdf.getallorder());
}
@GetMapping("/getorderbydate")
public ResponseEntity<List<PdfSaver>> getOrderByDate(@RequestParam("date") String date) {
    try {
        LocalDate localDate = LocalDate.parse(date); // Convert string to LocalDate
        List<PdfSaver> orders = pdf.getoderbydate(localDate);
        return new ResponseEntity<>(orders, HttpStatus.OK);
    } catch (Exception e) {
        e.printStackTrace();
        return new ResponseEntity<>(null, HttpStatus.BAD_REQUEST);
    }
}

}
