using System.Collections.Generic;
using System.Threading.Tasks;
using Microsoft.EntityFrameworkCore;
using ModernizedApp.Data;
using ModernizedApp.Models;

namespace ModernizedApp.Services
{
    public interface ICustomerrecordService
    {
        Task<IEnumerable<CustomerrecordEntity>> GetAllAsync();
        Task<CustomerrecordEntity?> GetByIdAsync(int id);
        Task<CustomerrecordEntity> CreateAsync(CustomerrecordDto dto);
        Task<bool> DeleteAsync(int id);
    }

    public class CustomerrecordService : ICustomerrecordService
    {
        private readonly ApplicationDbContext _db;

        public CustomerrecordService(ApplicationDbContext db)
        {
            _db = db;
        }

        public async Task<IEnumerable<CustomerrecordEntity>> GetAllAsync()
        {
            return await _db.Customerrecords.ToListAsync();
        }

        public async Task<CustomerrecordEntity?> GetByIdAsync(int id)
        {
            return await _db.Customerrecords.FindAsync(id);
        }

        public async Task<CustomerrecordEntity> CreateAsync(CustomerrecordDto dto)
        {
            var entity = new CustomerrecordEntity();
            _db.Customerrecords.Add(entity);
            await _db.SaveChangesAsync();
            return entity;
        }

        public async Task<bool> DeleteAsync(int id)
        {
            var item = await _db.Customerrecords.FindAsync(id);
            if (item == null) return false;
            _db.Customerrecords.Remove(item);
            await _db.SaveChangesAsync();
            return true;
        }
    }
}