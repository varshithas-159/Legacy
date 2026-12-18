<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Factories\HasFactory;
use Illuminate\Database\Eloquent\Model;

class Customer extends Model
{
    use HasFactory;

    protected $table = 'customers';
    protected $fillable = ['id', 'cif_id', 'tax_id_type', 'tax_id', 'last_name', 'first_name', 'middle_initial', 'suffix', 'addr_line1', 'addr_line2', 'city', 'state', 'zip', 'zip4', 'country', 'phone_primary', 'phone_alt', 'email', 'kyc_status', 'kyc_date', 'aml_risk', 'cra_code', 'rel_officer', 'segment', 'status', 'open_date', 'maint_date', 'maint_user'];
}