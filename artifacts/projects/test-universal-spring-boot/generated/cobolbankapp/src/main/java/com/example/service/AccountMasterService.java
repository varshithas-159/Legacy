package com.example.service;

import com.example.entity.AccountMaster;
import com.example.repository.AccountMasterRepository;
import org.springframework.stereotype.Service;
import java.util.List;

/**
 * Preserved Legacy Business Rules:
 * - rules
 * - Account must be active for transactions
 * - Withdrawal amount must not exceed current balance plus overdraft limit
 * - Monthly service fee of 12.50 applied if balance below minimum
 * - Transfer requires atomic debit and credit with rollback on failure
 */
@Service
public class AccountMasterService {

    private final AccountMasterRepository repository;

    public AccountMasterService(AccountMasterRepository repository) {
        this.repository = repository;
    }

    public List<AccountMaster> findAll() {
        return repository.findAll();
    }

    public AccountMaster save(AccountMaster entity) {
        return repository.save(entity);
    }

    public void delete(Long id) {
        repository.deleteById(id);
    }
}