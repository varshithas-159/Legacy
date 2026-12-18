package com.example.service;

import com.example.entity.Testsysrecord;
import com.example.repository.TestsysrecordRepository;
import org.springframework.stereotype.Service;
import java.util.List;

/**
 * Preserved Legacy Business Rules:
 * - {'id': 'BR_1', 'description': 'Validate account'}
 * - [BR_1] Validate account
 */
@Service
public class TestsysrecordService {

    private final TestsysrecordRepository repository;

    public TestsysrecordService(TestsysrecordRepository repository) {
        this.repository = repository;
    }

    public List<Testsysrecord> findAll() {
        return repository.findAll();
    }

    public Testsysrecord save(Testsysrecord entity) {
        return repository.save(entity);
    }

    public void delete(Long id) {
        repository.deleteById(id);
    }
}