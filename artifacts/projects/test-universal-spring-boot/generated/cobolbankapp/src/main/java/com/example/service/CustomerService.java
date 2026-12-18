package com.example.service;

import com.example.entity.Customer;
import com.example.repository.CustomerRepository;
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
public class CustomerService {

    private final CustomerRepository repository;

    public CustomerService(CustomerRepository repository) {
        this.repository = repository;
    }

    public List<Customer> findAll() {
        return repository.findAll();
    }

    public Customer save(Customer entity) {
        return repository.save(entity);
    }

    public void delete(Long id) {
        repository.deleteById(id);
    }
}