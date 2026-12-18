using Microsoft.EntityFrameworkCore;
using ModernizedApp.Models;

namespace ModernizedApp.Data
{
    public class ApplicationDbContext : DbContext
    {
        public ApplicationDbContext(DbContextOptions<ApplicationDbContext> options) : base(options) { }

        public DbSet<CustomerrecordEntity> Customerrecords { get; set; } = null!;
        public DbSet<TransactionlogEntity> Transactionlogs { get; set; } = null!;
        public DbSet<AccountmasterEntity> Accountmasters { get; set; } = null!;
        public DbSet<CustomerEntity> Customers { get; set; } = null!;
        public DbSet<AccountEntity> Accounts { get; set; } = null!;
        public DbSet<TransactionEntity> Transactions { get; set; } = null!;
    }
}