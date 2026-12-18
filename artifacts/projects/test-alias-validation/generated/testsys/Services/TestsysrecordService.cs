using System.Collections.Generic;
using System.Threading.Tasks;
using Microsoft.EntityFrameworkCore;
using ModernizedApp.Data;
using ModernizedApp.Models;

namespace ModernizedApp.Services
{
    public interface ITestsysrecordService
    {
        Task<IEnumerable<TestsysrecordEntity>> GetAllAsync();
        Task<TestsysrecordEntity?> GetByIdAsync(int id);
        Task<TestsysrecordEntity> CreateAsync(TestsysrecordDto dto);
        Task<bool> DeleteAsync(int id);
    }

    public class TestsysrecordService : ITestsysrecordService
    {
        private readonly ApplicationDbContext _db;

        public TestsysrecordService(ApplicationDbContext db)
        {
            _db = db;
        }

        public async Task<IEnumerable<TestsysrecordEntity>> GetAllAsync()
        {
            return await _db.Testsysrecords.ToListAsync();
        }

        public async Task<TestsysrecordEntity?> GetByIdAsync(int id)
        {
            return await _db.Testsysrecords.FindAsync(id);
        }

        public async Task<TestsysrecordEntity> CreateAsync(TestsysrecordDto dto)
        {
            var entity = new TestsysrecordEntity();
            _db.Testsysrecords.Add(entity);
            await _db.SaveChangesAsync();
            return entity;
        }

        public async Task<bool> DeleteAsync(int id)
        {
            var item = await _db.Testsysrecords.FindAsync(id);
            if (item == null) return false;
            _db.Testsysrecords.Remove(item);
            await _db.SaveChangesAsync();
            return true;
        }
    }
}