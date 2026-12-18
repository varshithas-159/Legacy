using System.Collections.Generic;
using System.Threading.Tasks;
using Microsoft.EntityFrameworkCore;
using ModernizedApp.Data;
using ModernizedApp.Models;

namespace ModernizedApp.Services
{
    public interface IAccountService
    {
        Task<IEnumerable<AccountEntity>> GetAllAsync();
        Task<AccountEntity?> GetByIdAsync(int id);
        Task<AccountEntity> CreateAsync(AccountDto dto);
        Task<bool> DeleteAsync(int id);
    }

    public class AccountService : IAccountService
    {
        private readonly ApplicationDbContext _db;

        public AccountService(ApplicationDbContext db)
        {
            _db = db;
        }

        public async Task<IEnumerable<AccountEntity>> GetAllAsync()
        {
            return await _db.Accounts.ToListAsync();
        }

        public async Task<AccountEntity?> GetByIdAsync(int id)
        {
            return await _db.Accounts.FindAsync(id);
        }

        public async Task<AccountEntity> CreateAsync(AccountDto dto)
        {
            var entity = new AccountEntity();
            _db.Accounts.Add(entity);
            await _db.SaveChangesAsync();
            return entity;
        }

        public async Task<bool> DeleteAsync(int id)
        {
            var item = await _db.Accounts.FindAsync(id);
            if (item == null) return false;
            _db.Accounts.Remove(item);
            await _db.SaveChangesAsync();
            return true;
        }
    }
}