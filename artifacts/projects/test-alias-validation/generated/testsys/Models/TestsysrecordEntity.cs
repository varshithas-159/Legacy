using System;
using System.ComponentModel.DataAnnotations;

namespace ModernizedApp.Models
{
    public class TestsysrecordEntity
    {
        [Key]
        public int Id { get; set; }
        public int Id { get; set; } = default!;
        public string Code { get; set; } = default!;
        public string Name { get; set; } = default!;
        public string Status { get; set; } = default!;
        public DateTime CreatedAt { get; set; } = DateTime.UtcNow;
        public DateTime UpdatedAt { get; set; } = DateTime.UtcNow;
    }
}