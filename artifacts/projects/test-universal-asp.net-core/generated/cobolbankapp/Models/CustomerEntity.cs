using System;
using System.ComponentModel.DataAnnotations;

namespace ModernizedApp.Models
{
    public class CustomerEntity
    {
        [Key]
        public int Id { get; set; }
        public int Id { get; set; } = default!;
        public string Cifid { get; set; } = default!;
        public string Taxidtype { get; set; } = default!;
        public string Taxid { get; set; } = default!;
        public string Lastname { get; set; } = default!;
        public string Firstname { get; set; } = default!;
        public string Middleinitial { get; set; } = default!;
        public string Suffix { get; set; } = default!;
        public string Addrline1 { get; set; } = default!;
        public string Addrline2 { get; set; } = default!;
        public string City { get; set; } = default!;
        public string State { get; set; } = default!;
        public string Zip { get; set; } = default!;
        public string Zip4 { get; set; } = default!;
        public string Country { get; set; } = default!;
        public string Phoneprimary { get; set; } = default!;
        public string Phonealt { get; set; } = default!;
        public string Email { get; set; } = default!;
        public string Kycstatus { get; set; } = default!;
        public string Kycdate { get; set; } = default!;
        public string Amlrisk { get; set; } = default!;
        public string Cracode { get; set; } = default!;
        public string Relofficer { get; set; } = default!;
        public string Segment { get; set; } = default!;
        public string Status { get; set; } = default!;
        public string Opendate { get; set; } = default!;
        public string Maintdate { get; set; } = default!;
        public string Maintuser { get; set; } = default!;
        public DateTime CreatedAt { get; set; } = DateTime.UtcNow;
        public DateTime UpdatedAt { get; set; } = DateTime.UtcNow;
    }
}