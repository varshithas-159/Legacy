using System.Collections.Generic;
using System.Threading.Tasks;
using Microsoft.EntityFrameworkCore;
using ModernizedApp.Data;
using ModernizedApp.Models;

namespace ModernizedApp.Services
{
    public interface ICustomerService
    {
        Task<IEnumerable<CustomerEntity>> GetAllAsync();
        Task<CustomerEntity?> GetByIdAsync(int id);
        Task<CustomerEntity> CreateAsync(CustomerDto dto);
        Task<bool> DeleteAsync(int id);
    }

    public class CustomerService : ICustomerService
    {
        private readonly ApplicationDbContext _db;

        public CustomerService(ApplicationDbContext db)
        {
            _db = db;
        }

        public async Task<IEnumerable<CustomerEntity>> GetAllAsync()
        {
            return await _db.Customers.ToListAsync();
        }

        public async Task<CustomerEntity?> GetByIdAsync(int id)
        {
            return await _db.Customers.FindAsync(id);
        }

        public async Task<CustomerEntity> CreateAsync(CustomerDto dto)
        {
            var entity = new CustomerEntity();
            _db.Customers.Add(entity);
            await _db.SaveChangesAsync();
            return entity;
        }

        public async Task<bool> DeleteAsync(int id)
        {
            var item = await _db.Customers.FindAsync(id);
            if (item == null) return false;
            _db.Customers.Remove(item);
            await _db.SaveChangesAsync();
            return true;
        }
    }
}