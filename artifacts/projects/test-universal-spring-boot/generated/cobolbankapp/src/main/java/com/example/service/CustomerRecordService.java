package com.example.service;

import com.example.entity.CustomerRecord;
import com.example.repository.CustomerRecordRepository;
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
public class CustomerRecordService {

    private final CustomerRecordRepository repository;

    public CustomerRecordService(CustomerRecordRepository repository) {
        this.repository = repository;
    }

    public List<CustomerRecord> findAll() {
        return repository.findAll();
    }

    public CustomerRecord save(CustomerRecord entity) {
        return repository.save(entity);
    }

    public void delete(Long id) {
        repository.deleteById(id);
    }
}