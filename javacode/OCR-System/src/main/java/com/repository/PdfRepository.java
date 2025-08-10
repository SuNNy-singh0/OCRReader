package com.repository;

import java.time.LocalDate;
import java.util.List;

import org.springframework.data.jpa.repository.JpaRepository;

import com.entity.PdfSaver;

public interface PdfRepository extends JpaRepository<PdfSaver, Integer>{
 List<PdfSaver> findByOrderDate(LocalDate date);
}
