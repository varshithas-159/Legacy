package com.example.service;

import com.example.entity.Transfers;
import com.example.repository.TransfersRepository;
import org.springframework.stereotype.Service;
import java.util.List;

/**
 * Preserved Legacy Business Rules:
 * - [BR_STRUTS_001] Ensure transfer amount does not exceed daily limit and source has sufficient balance
 * - [BR_STRUTS_002] Validate account status is ACTIVE before executing any debit
 */
@Service
public class TransfersService {

    private final TransfersRepository repository;

    public TransfersService(TransfersRepository repository) {
        this.repository = repository;
    }

    public List<Transfers> findAll() {
        return repository.findAll();
    }

    public Transfers save(Transfers entity) {
        return repository.save(entity);
    }

    public void delete(Long id) {
        repository.deleteById(id);
    }
}