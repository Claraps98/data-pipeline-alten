MERGE `data-pipeline-alten.INTEGRATION.integration_prueba_tecnica` AS T
USING (

  SELECT
    -- Hash único combinando el id del usuario y la fecha del día
    FARM_FINGERPRINT(CONCAT(CAST(id AS STRING), '_', CAST(CURRENT_DATE() AS STRING))) AS sk_user,
    id,
    firstName,
    lastName,
    CONCAT(firstName, ' ', lastName) AS fullName, 
    age,
    gender,
    email,
    phone,
    username,
    role,
    CURRENT_DATE() AS md_incremental_key -- Fecha de la carga de los datos
  FROM `data-pipeline-alten.SANDBOX_users.users`
  QUALIFY ROW_NUMBER() OVER (PARTITION BY id ORDER BY id) = 1 -- Limpiar duplicados

) AS S
ON T.sk_user = S.sk_user
WHEN NOT MATCHED THEN
    INSERT ROW;