X=unreal; ar=X.AssetRegistryHelpers.get_asset_registry()
A=ar.get_assets(X.ARFilter(package_paths=['/501b7e32-197f-4918-85fb-e556f28c8ee5'],recursive_paths=True))
vs=X.get_editor_subsystem(X.EditorValidatorSubsystem)
s=X.ValidateAssetsSettings(); 
for k,v in (('skip_excluded_directories',False),('show_if_no_failures',True),('validation_usecase',X.DataValidationUsecase.SCRIPT)):
    try: s.set_editor_property(k,v)
    except Exception as e: P('noprop',k)
r=vs.validate_assets_with_settings(list(A),s)
P('assets',len(A),'result',r)
