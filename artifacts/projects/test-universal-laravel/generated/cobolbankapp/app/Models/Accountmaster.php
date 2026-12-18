<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Factories\HasFactory;
use Illuminate\Database\Eloquent\Model;

class Accountmaster extends Model
{
    use HasFactory;

    protected $table = 'accountmasters';
    protected $fillable = ['name'];
}