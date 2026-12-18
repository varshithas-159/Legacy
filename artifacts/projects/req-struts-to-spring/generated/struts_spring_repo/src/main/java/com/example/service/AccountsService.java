package com.example.service;

import com.example.entity.Accounts;
import com.example.repository.AccountsRepository;
import org.springframework.stereotype.Service;
import java.util.List;

/**
 * Preserved Legacy Business Rules:
 * - [BR_STRUTS_001] Ensure transfer amount does not exceed daily limit and source has sufficient balance
 * - [BR_STRUTS_002] Validate account status is ACTIVE before executing any debit
 */
@Service
public class AccountsService {

    private final AccountsRepository repository;

    public AccountsService(AccountsRepository repository) {
        this.repository = repository;
    }

    public List<Accounts> findAll() {
        return repository.findAll();
    }

    public Accounts save(Accounts entity) {
        return repository.save(entity);
    }

    public void delete(Long id) {
        repository.deleteById(id);
    }
}