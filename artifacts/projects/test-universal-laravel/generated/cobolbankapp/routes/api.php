<?php

use Illuminate\Support\Facades\Route;

Route::get('/health', function () { return response()->json(['status' => 'healthy', 'service' => 'modernized-app']); });
Route::get('/info', function () { return response()->json(['framework' => 'Laravel 10', 'language' => 'PHP', 'version' => '8.2']); });
Route::apiResource('customerrecords', \App\Http\Controllers\CustomerrecordController::class);
Route::apiResource('transactionlogs', \App\Http\Controllers\TransactionlogController::class);
Route::apiResource('accountmasters', \App\Http\Controllers\AccountmasterController::class);
Route::apiResource('customers', \App\Http\Controllers\CustomerController::class);
Route::apiResource('accounts', \App\Http\Controllers\AccountController::class);
Route::apiResource('transactions', \App\Http\Controllers\TransactionController::class);
Route::post('/bank/balance', function (\Illuminate\Http\Request $request) { return response()->json(['status' => 'success', 'operation' => 'GET_bank_balance', 'data' => $request->all()]); });
Route::post('/bank/deposit', function (\Illuminate\Http\Request $request) { return response()->json(['status' => 'success', 'operation' => 'POST_bank_deposit', 'data' => $request->all()]); });
Route::post('/bank/withdraw', function (\Illuminate\Http\Request $request) { return response()->json(['status' => 'success', 'operation' => 'POST_bank_withdraw', 'data' => $request->all()]); });
Route::post('/bank/transfer', function (\Illuminate\Http\Request $request) { return response()->json(['status' => 'success', 'operation' => 'POST_bank_transfer', 'data' => $request->all()]); });
Route::post('/bank/balance', function (\Illuminate\Http\Request $request) { return response()->json(['status' => 'success', 'operation' => 'bank_balance', 'data' => $request->all()]); });
Route::post('/bank/deposit', function (\Illuminate\Http\Request $request) { return response()->json(['status' => 'success', 'operation' => 'bank_deposit', 'data' => $request->all()]); });
Route::post('/bank/withdraw', function (\Illuminate\Http\Request $request) { return response()->json(['status' => 'success', 'operation' => 'bank_withdraw', 'data' => $request->all()]); });
Route::post('/bank/transfer', function (\Illuminate\Http\Request $request) { return response()->json(['status' => 'success', 'operation' => 'bank_transfer', 'data' => $request->all()]); });