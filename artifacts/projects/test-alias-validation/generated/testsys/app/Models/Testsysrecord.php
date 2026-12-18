<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Factories\HasFactory;
use Illuminate\Database\Eloquent\Model;

class Testsysrecord extends Model
{
    use HasFactory;

    protected $table = 'testsysrecords';
    protected $fillable = ['id', 'code', 'name', 'status'];
}