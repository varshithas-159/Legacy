using System.Collections.Generic;
using System.Threading.Tasks;
using Microsoft.EntityFrameworkCore;
using ModernizedApp.Data;
using ModernizedApp.Models;

namespace ModernizedApp.Services
{
    public interface ITransactionService
    {
        Task<IEnumerable<TransactionEntity>> GetAllAsync();
        Task<TransactionEntity?> GetByIdAsync(int id);
        Task<TransactionEntity> CreateAsync(TransactionDto dto);
        Task<bool> DeleteAsync(int id);
    }

    public class TransactionService : ITransactionService
    {
        private readonly ApplicationDbContext _db;

        public TransactionService(ApplicationDbContext db)
        {
            _db = db;
        }

        public async Task<IEnumerable<TransactionEntity>> GetAllAsync()
        {
            return await _db.Transactions.ToListAsync();
        }

        public async Task<TransactionEntity?> GetByIdAsync(int id)
        {
            return await _db.Transactions.FindAsync(id);
        }

        public async Task<TransactionEntity> CreateAsync(TransactionDto dto)
        {
            var entity = new TransactionEntity();
            _db.Transactions.Add(entity);
            await _db.SaveChangesAsync();
            return entity;
        }

        public async Task<bool> DeleteAsync(int id)
        {
            var item = await _db.Transactions.FindAsync(id);
            if (item == null) return false;
            _db.Transactions.Remove(item);
            await _db.SaveChangesAsync();
            return true;
        }
    }
}