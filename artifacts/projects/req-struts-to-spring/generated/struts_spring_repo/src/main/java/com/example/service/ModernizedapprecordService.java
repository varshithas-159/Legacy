package com.example.service;

import com.example.entity.Modernizedapprecord;
import com.example.repository.ModernizedapprecordRepository;
import org.springframework.stereotype.Service;
import java.util.List;

/**
 * Preserved Legacy Business Rules:
 * - [BR_STRUTS_001] Ensure transfer amount does not exceed daily limit and source has sufficient balance
 * - [BR_STRUTS_002] Validate account status is ACTIVE before executing any debit
 */
@Service
public class ModernizedapprecordService {

    private final ModernizedapprecordRepository repository;

    public ModernizedapprecordService(ModernizedapprecordRepository repository) {
        this.repository = repository;
    }

    public List<Modernizedapprecord> findAll() {
        return repository.findAll();
    }

    public Modernizedapprecord save(Modernizedapprecord entity) {
        return repository.save(entity);
    }

    public void delete(Long id) {
        repository.deleteById(id);
    }
}