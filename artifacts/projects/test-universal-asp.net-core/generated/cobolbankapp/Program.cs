using Microsoft.AspNetCore.Builder;
using Microsoft.EntityFrameworkCore;
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using ModernizedApp.Data;
using ModernizedApp.Services;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddControllers();
builder.Services.AddEndpointsApiExplorer();
builder.Services.AddSwaggerGen();

builder.Services.AddDbContext<ApplicationDbContext>(options =>
    options.UseSqlite(builder.Configuration.GetConnectionString("DefaultConnection") ?? "Data Source=modernized.db"));

builder.Services.AddScoped<ICustomerrecordService, CustomerrecordService>();
builder.Services.AddScoped<ITransactionlogService, TransactionlogService>();
builder.Services.AddScoped<IAccountmasterService, AccountmasterService>();
builder.Services.AddScoped<ICustomerService, CustomerService>();
builder.Services.AddScoped<IAccountService, AccountService>();
builder.Services.AddScoped<ITransactionService, TransactionService>();
builder.Services.AddScoped<IServicesService, ServicesService>();
builder.Services.AddScoped<IBankingserviceService, BankingserviceService>();

var app = builder.Build();

if (app.Environment.IsDevelopment())
{
    app.UseSwagger();
    app.UseSwaggerUI();
}

app.UseHttpsRedirection();
app.UseAuthorization();
app.MapControllers();

app.MapGet("/health", () => new { status = "healthy", service = "cobolbankapp" });
app.MapGet("/api/info", () => new { framework = "ASP.NET Core", version = "8.0", language = "C#" });

app.Run();

public partial class Program { }