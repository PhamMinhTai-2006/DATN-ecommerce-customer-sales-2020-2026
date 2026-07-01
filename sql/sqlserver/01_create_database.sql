/*
Create SQL Server database for DATN ecommerce data warehouse.
Run this file first in SSMS.
*/

IF DB_ID(N'DATN_Ecommerce') IS NULL
BEGIN
    CREATE DATABASE DATN_Ecommerce;
END;
GO

USE DATN_Ecommerce;
GO

SELECT
    DB_NAME() AS current_database,
    'DATN_Ecommerce database is ready' AS status;
GO
