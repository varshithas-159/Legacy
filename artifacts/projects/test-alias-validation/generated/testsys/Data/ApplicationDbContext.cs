using Microsoft.EntityFrameworkCore;
using ModernizedApp.Models;

namespace ModernizedApp.Data
{
    public class ApplicationDbContext : DbContext
    {
        public ApplicationDbContext(DbContextOptions<ApplicationDbContext> options) : base(options) { }

        public DbSet<TestsysrecordEntity> Testsysrecords { get; set; } = null!;
    }
}