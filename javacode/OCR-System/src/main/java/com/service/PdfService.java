package com.service;

import java.time.LocalDate;
import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import com.entity.PdfSaver;
import com.repository.PdfRepository;

@Service
public class PdfService {
@Autowired
private PdfRepository repo;

public PdfSaver saveorder(PdfSaver pdf) {
	return repo.save(pdf);
}
public List<PdfSaver> getallorder(){
	return repo.findAll();
}
public List<PdfSaver> getoderbydate(LocalDate date){
	return repo.findByOrderDate(date);
}
}
