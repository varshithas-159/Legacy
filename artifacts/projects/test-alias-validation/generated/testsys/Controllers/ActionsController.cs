using System.Threading.Tasks;
using Microsoft.AspNetCore.Mvc;

namespace ModernizedApp.Controllers
{
    [ApiController]
    [Route("api")]
    public class ActionsController : ControllerBase
    {
        [HttpPost("api/testsys_records/{code}")]
        public async Task<IActionResult> Gettestsysrecord([FromBody] object? payload = null)
        {
            await Task.Yield();
            return Ok(new { status = "success", operation = "get_testsysrecord", result = payload });
        }
        [HttpPost("api/testsys_records")]
        public async Task<IActionResult> Listtestsysrecords([FromBody] object? payload = null)
        {
            await Task.Yield();
            return Ok(new { status = "success", operation = "list_testsys_records", result = payload });
        }
        [HttpPost("api/testsys_records")]
        public async Task<IActionResult> Createtestsysrecord([FromBody] object? payload = null)
        {
            await Task.Yield();
            return Ok(new { status = "success", operation = "create_testsysrecord", result = payload });
        }
    }
}