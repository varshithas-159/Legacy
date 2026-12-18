using System;
using System.ComponentModel.DataAnnotations;

namespace ModernizedApp.Models
{
    public class TransactionEntity
    {
        [Key]
        public int Id { get; set; }
        public int Id { get; set; } = default!;
        public string Txnid { get; set; } = default!;
        public string Seqnum { get; set; } = default!;
        public string Acctnum { get; set; } = default!;
        public string Cifid { get; set; } = default!;
        public string Effdt { get; set; } = default!;
        public string Postdt { get; set; } = default!;
        public string Posttime { get; set; } = default!;
        public string Txntype { get; set; } = default!;
        public string Drcr { get; set; } = default!;
        public decimal Amount { get; set; } = default!;
        public decimal Runbal { get; set; } = default!;
        public string Channel { get; set; } = default!;
        public string Tellerid { get; set; } = default!;
        public string Terminalid { get; set; } = default!;
        public string Authcode { get; set; } = default!;
        public string Refnum { get; set; } = default!;
        public string Description { get; set; } = default!;
        public string Batchnum { get; set; } = default!;
        public string Cyclenum { get; set; } = default!;
        public string Gldracct { get; set; } = default!;
        public string Glcracct { get; set; } = default!;
        public string Revflag { get; set; } = default!;
        public string Revorigseq { get; set; } = default!;
        public string Status { get; set; } = default!;
        public DateTime CreatedAt { get; set; } = DateTime.UtcNow;
        public DateTime UpdatedAt { get; set; } = DateTime.UtcNow;
    }
}