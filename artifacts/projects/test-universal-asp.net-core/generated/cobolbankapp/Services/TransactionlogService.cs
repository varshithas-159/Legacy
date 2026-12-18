using System.Collections.Generic;
using System.Threading.Tasks;
using Microsoft.EntityFrameworkCore;
using ModernizedApp.Data;
using ModernizedApp.Models;

namespace ModernizedApp.Services
{
    public interface ITransactionlogService
    {
        Task<IEnumerable<TransactionlogEntity>> GetAllAsync();
        Task<TransactionlogEntity?> GetByIdAsync(int id);
        Task<TransactionlogEntity> CreateAsync(TransactionlogDto dto);
        Task<bool> DeleteAsync(int id);
    }

    public class TransactionlogService : ITransactionlogService
    {
        private readonly ApplicationDbContext _db;

        public TransactionlogService(ApplicationDbContext db)
        {
            _db = db;
        }

        public async Task<IEnumerable<TransactionlogEntity>> GetAllAsync()
        {
            return await _db.Transactionlogs.ToListAsync();
        }

        public async Task<TransactionlogEntity?> GetByIdAsync(int id)
        {
            return await _db.Transactionlogs.FindAsync(id);
        }

        public async Task<TransactionlogEntity> CreateAsync(TransactionlogDto dto)
        {
            var entity = new TransactionlogEntity();
            _db.Transactionlogs.Add(entity);
            await _db.SaveChangesAsync();
            return entity;
        }

        public async Task<bool> DeleteAsync(int id)
        {
            var item = await _db.Transactionlogs.FindAsync(id);
            if (item == null) return false;
            _db.Transactionlogs.Remove(item);
            await _db.SaveChangesAsync();
            return true;
        }
    }
}