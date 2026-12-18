using System.Collections.Generic;
using System.Threading.Tasks;
using Microsoft.EntityFrameworkCore;
using ModernizedApp.Data;
using ModernizedApp.Models;

namespace ModernizedApp.Services
{
    public interface IAccountmasterService
    {
        Task<IEnumerable<AccountmasterEntity>> GetAllAsync();
        Task<AccountmasterEntity?> GetByIdAsync(int id);
        Task<AccountmasterEntity> CreateAsync(AccountmasterDto dto);
        Task<bool> DeleteAsync(int id);
    }

    public class AccountmasterService : IAccountmasterService
    {
        private readonly ApplicationDbContext _db;

        public AccountmasterService(ApplicationDbContext db)
        {
            _db = db;
        }

        public async Task<IEnumerable<AccountmasterEntity>> GetAllAsync()
        {
            return await _db.Accountmasters.ToListAsync();
        }

        public async Task<AccountmasterEntity?> GetByIdAsync(int id)
        {
            return await _db.Accountmasters.FindAsync(id);
        }

        public async Task<AccountmasterEntity> CreateAsync(AccountmasterDto dto)
        {
            var entity = new AccountmasterEntity();
            _db.Accountmasters.Add(entity);
            await _db.SaveChangesAsync();
            return entity;
        }

        public async Task<bool> DeleteAsync(int id)
        {
            var item = await _db.Accountmasters.FindAsync(id);
            if (item == null) return false;
            _db.Accountmasters.Remove(item);
            await _db.SaveChangesAsync();
            return true;
        }
    }
}