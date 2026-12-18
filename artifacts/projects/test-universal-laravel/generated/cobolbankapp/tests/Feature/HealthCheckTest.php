<?php

namespace Tests\Feature;

use Tests\TestCase;

class HealthCheckTest extends TestCase
{
    public function test_health_check_returns_ok(): void
    {
        $response = $this->getJson('/api/health');
        $response->assertStatus(200);
        $response->assertJson(['status' => 'healthy']);
    }

    public function test_api_info_returns_correct_framework(): void
    {
        $response = $this->getJson('/api/info');
        $response->assertStatus(200);
        $response->assertJson(['framework' => 'Laravel 10']);
    }
}
