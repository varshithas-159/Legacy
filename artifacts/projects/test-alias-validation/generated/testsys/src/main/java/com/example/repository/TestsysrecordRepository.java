package com.example.repository;

import com.example.entity.Testsysrecord;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface TestsysrecordRepository extends JpaRepository<Testsysrecord, Long> {
}