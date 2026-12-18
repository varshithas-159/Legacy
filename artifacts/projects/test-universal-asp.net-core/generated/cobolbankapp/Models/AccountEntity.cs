using System;
using System.ComponentModel.DataAnnotations;

namespace ModernizedApp.Models
{
    public class AccountEntity
    {
        [Key]
        public int Id { get; set; }
        public int Id { get; set; } = default!;
        public string Acctnum { get; set; } = default!;
        public string Cifid { get; set; } = default!;
        public string Prodcode { get; set; } = default!;
        public string Proddesc { get; set; } = default!;
        public string Status { get; set; } = default!;
        public string Opendt { get; set; } = default!;
        public string Closedt { get; set; } = default!;
        public decimal Ledgerbal { get; set; } = default!;
        public decimal Availbal { get; set; } = default!;
        public decimal Holdbal { get; set; } = default!;
        public decimal Uncollbal { get; set; } = default!;
        public decimal Odlimit { get; set; } = default!;
        public decimal Creditlimit { get; set; } = default!;
        public decimal Intrate { get; set; } = default!;
        public decimal Intaccrued { get; set; } = default!;
        public decimal Intytd { get; set; } = default!;
        public decimal Intprioryr { get; set; } = default!;
        public string Intlastcalc { get; set; } = default!;
        public string Maturitydt { get; set; } = default!;
        public string Costcenter { get; set; } = default!;
        public string Glacct { get; set; } = default!;
        public string Officer { get; set; } = default!;
        public string Currency { get; set; } = default!;
        public string Stmtcycle { get; set; } = default!;
        public string Stmtlastdt { get; set; } = default!;
        public string Restrictcd { get; set; } = default!;
        public int Regdctr { get; set; } = default!;
        public string Taxrptg { get; set; } = default!;
        public string Branch { get; set; } = default!;
        public string Lastactivitydt { get; set; } = default!;
        public string Maintdt { get; set; } = default!;
        public string Maintuser { get; set; } = default!;
        public DateTime CreatedAt { get; set; } = DateTime.UtcNow;
        public DateTime UpdatedAt { get; set; } = DateTime.UtcNow;
    }
}