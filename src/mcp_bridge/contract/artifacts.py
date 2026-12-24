from __future__ import annotations

import json

_CAPABILITY_MATRIX_JSON = r"""
{
  "contractVersion": "pbpk-mcp.v1",
  "entries": [
    {
      "backend": "ospsuite",
      "catalogDiscovery": "yes",
      "deterministicExecution": "yes",
      "deterministicResults": "yes",
      "id": "pkml-transfer-file",
      "label": "PK-Sim / MoBi transfer file (.pkml)",
      "loadIntoSession": "yes",
      "notes": [
        "Optional sidecars can enrich qualification metadata and parameter provenance.",
        "Population simulation is not exposed as a generic OSPSuite .pkml capability in the current public contract."
      ],
      "oecdDossierExport": "yes",
      "policy": "runtime-supported",
      "populationExecution": "no",
      "populationResults": "no",
      "requestValidation": "yes",
      "runtimeFormat": "pkml",
      "staticManifestValidation": "yes",
      "verification": "yes"
    },
    {
      "backend": "rxode2",
      "catalogDiscovery": "yes",
      "deterministicExecution": "yes",
      "deterministicResults": "yes",
      "id": "contract-complete-r-model",
      "label": "Contract-complete MCP-ready R model (.R)",
      "loadIntoSession": "yes",
      "notes": [
        "Population workflows depend on the model declaring the population capability and implementing the required runtime hook.",
        "Richer OECD-oriented evidence can be supplied through module hooks and companion bundles."
      ],
      "oecdDossierExport": "yes",
      "policy": "runtime-supported",
      "populationExecution": "conditional",
      "populationResults": "conditional",
      "requestValidation": "yes",
      "runtimeFormat": "r",
      "staticManifestValidation": "yes",
      "verification": "yes"
    },
    {
      "backend": "rxode2",
      "catalogDiscovery": "yes",
      "deterministicExecution": "no",
      "deterministicResults": "no",
      "id": "discoverable-incomplete-r-model",
      "label": "Discoverable but incomplete R module (.R)",
      "loadIntoSession": "no",
      "notes": [
        "An .R file may still appear in discovery before it satisfies the expected PBPK MCP hook contract.",
        "validate_model_manifest is the intended pre-load surface for diagnosing missing hooks and dossier gaps."
      ],
      "oecdDossierExport": "no",
      "policy": "discoverable-but-not-runnable",
      "populationExecution": "no",
      "populationResults": "no",
      "requestValidation": "no",
      "runtimeFormat": "r",
      "staticManifestValidation": "yes",
      "verification": "no"
    },
    {
      "backend": null,
      "catalogDiscovery": "no",
      "deterministicExecution": "no",
      "deterministicResults": "no",
      "id": "pksim5-project",
      "label": "PK-Sim project file (.pksim5)",
      "loadIntoSession": "no",
      "notes": [
        "Direct .pksim5 loading is rejected early.",
        "Export the project to .pkml before runtime use."
      ],
      "oecdDossierExport": "no",
      "policy": "conversion-only",
      "populationExecution": "no",
      "populationResults": "no",
      "requestValidation": "no",
      "runtimeFormat": "pksim5",
      "staticManifestValidation": "no",
      "verification": "no"
    },
    {
      "backend": null,
      "catalogDiscovery": "no",
      "deterministicExecution": "no",
      "deterministicResults": "no",
      "id": "berkeley-madonna-source",
      "label": "Berkeley Madonna source model (.mmd)",
      "loadIntoSession": "no",
      "notes": [
        "Direct .mmd loading is rejected early.",
        "Convert the model to .pkml or an MCP-ready .R module before runtime use."
      ],
      "oecdDossierExport": "no",
      "policy": "conversion-only",
      "populationExecution": "no",
      "populationResults": "no",
      "requestValidation": "no",
      "runtimeFormat": "mmd",
      "staticManifestValidation": "no",
      "verification": "no"
    }
  ],
  "statusLegend": {
    "conditional": "Supported only when the model or request satisfies declared capability conditions.",
    "no": "Not part of the published workflow for this input class.",
    "yes": "Supported directly by the published PBPK MCP workflow."
  }
}
"""

_CONTRACT_MANIFEST_JSON = r"""
{
  "artifactClasses": {
    "legacy-excluded": {
      "description": "Historical or non-PBPK-side artifacts that are intentionally outside pbpk-mcp.v1."
    },
    "normative": {
      "description": "Machine-readable artifacts that define the published pbpk-mcp.v1 contract."
    },
    "supporting": {
      "description": "Human-facing or release-facing artifacts that support the contract without defining it."
    }
  },
  "artifactCounts": {
    "examples": 8,
    "schemas": 8,
    "supporting": 34
  },
  "capabilityMatrix": {
    "classification": "normative",
    "relativePath": "docs/architecture/capability_matrix.json",
    "sha256": "bdc2169d99343f38c5a7dea91306d46704104d488442e4161812dfb63ac6da03"
  },
  "contractManifest": {
    "classification": "normative",
    "relativePath": "docs/architecture/contract_manifest.json"
  },
  "contractVersion": "pbpk-mcp.v1",
  "id": "pbpk-contract-manifest.v1",
  "legacyArtifactPolicy": [
    {
      "classification": "legacy-excluded",
      "reason": "Legacy literature extraction schema retained outside the PBPK-side pbpk-mcp.v1 object family.",
      "relativePath": "schemas/extraction-record.json"
    }
  ],
  "legacyArtifactsExcluded": [
    "schemas/extraction-record.json"
  ],
  "mcpResourceUris": {
    "capabilityMatrix": "pbpk://capability-matrix",
    "contractManifest": "pbpk://contract-manifest",
    "models": "pbpk://models",
    "parametersTemplate": "pbpk://parameters/{simulationId}",
    "releaseBundleManifest": "pbpk://release-bundle-manifest",
    "schemaCatalog": "pbpk://schemas/catalog",
    "schemaTemplate": "pbpk://schemas/{schemaId}",
    "simulations": "pbpk://simulations"
  },
  "resourceEndpoints": {
    "capabilityMatrix": "/mcp/resources/capability-matrix",
    "contractManifest": "/mcp/resources/contract-manifest",
    "releaseBundleManifest": "/mcp/resources/release-bundle-manifest",
    "schemaCatalog": "/mcp/resources/schemas"
  },
  "schemas": [
    {
      "classification": "normative",
      "exampleRelativePath": "schemas/examples/assessmentContext.v1.example.json",
      "exampleSha256": "774828884b6705892187768b505b1c3f5e36ebe83d2a2f570847145297bf3d0c",
      "relativePath": "schemas/assessmentContext.v1.json",
      "schemaId": "assessmentContext.v1",
      "sha256": "2849beb31892bce04753f732e5bf538595a2a060b9c2c25d291f317640eda20c"
    },
    {
      "classification": "normative",
      "exampleRelativePath": "schemas/examples/berInputBundle.v1.example.json",
      "exampleSha256": "9a8e3c7899007dc4181ce002b0be8717ad7c21adb8c8f489e3d1245a16efd163",
      "relativePath": "schemas/berInputBundle.v1.json",
      "schemaId": "berInputBundle.v1",
      "sha256": "33ef182c56a8fe62d0714eab202936bde85c2712c6c8fe2d978da8594c31a630"
    },
    {
      "classification": "normative",
      "exampleRelativePath": "schemas/examples/internalExposureEstimate.v1.example.json",
      "exampleSha256": "0c036bb9fcbd90dd8ad48850f907b6edb4c228d15fa69ccbd65e21557ff1fab8",
      "relativePath": "schemas/internalExposureEstimate.v1.json",
      "schemaId": "internalExposureEstimate.v1",
      "sha256": "c10faa3b5102efe7469dd45a93127dcfb16790cf01d1804e1af10e289b6e9880"
    },
    {
      "classification": "normative",
      "exampleRelativePath": "schemas/examples/pbpkQualificationSummary.v1.example.json",
      "exampleSha256": "66bd8b255e52c125e72b18eaf36ea49ed95d0af5c6f4a050d483b5bb0e3697eb",
      "relativePath": "schemas/pbpkQualificationSummary.v1.json",
      "schemaId": "pbpkQualificationSummary.v1",
      "sha256": "20eb7f265c12d406d453614e8c3a704d19fb8ae6527390d9a9ed6f401cdec2d3"
    },
    {
      "classification": "normative",
      "exampleRelativePath": "schemas/examples/pointOfDepartureReference.v1.example.json",
      "exampleSha256": "9fc6d1c842bb3e26da85b7748a0359b247d8f322f840ce15b091efc965cacf00",
      "relativePath": "schemas/pointOfDepartureReference.v1.json",
      "schemaId": "pointOfDepartureReference.v1",
      "sha256": "daffc84aea8e2b1103f54144490670ac5083ae6b69bc447328ec6b72b86ba14d"
    },
    {
      "classification": "normative",
      "exampleRelativePath": "schemas/examples/uncertaintyHandoff.v1.example.json",
      "exampleSha256": "ef372636efb1a13dd26151618eaf440bbde90fad5e600b0ab13945187fb0a03c",
      "relativePath": "schemas/uncertaintyHandoff.v1.json",
      "schemaId": "uncertaintyHandoff.v1",
      "sha256": "4547fbcd1014e439abbf5f98ce1e19e0320be8e81eb30102d6a0099fce32d86e"
    },
    {
      "classification": "normative",
      "exampleRelativePath": "schemas/examples/uncertaintyRegisterReference.v1.example.json",
      "exampleSha256": "652fd3674c30263e5da3e299418327ec4d06811f75f661deff63b2d152b1841f",
      "relativePath": "schemas/uncertaintyRegisterReference.v1.json",
      "schemaId": "uncertaintyRegisterReference.v1",
      "sha256": "38808ece8fa55cc3b233f5b3966d480616983d953d0f8f7290cb6191e7222bb6"
    },
    {
      "classification": "normative",
      "exampleRelativePath": "schemas/examples/uncertaintySummary.v1.example.json",
      "exampleSha256": "9cb008aadd06a2fb4f12dae6ea46023e6f30f30011d851ad76ad9f0f2c9bd181",
      "relativePath": "schemas/uncertaintySummary.v1.json",
      "schemaId": "uncertaintySummary.v1",
      "sha256": "ea1f95e8bd2786468c0a946f0c2dbbba0045411024292affb052efd33c9e00c3"
    }
  ],
  "supportingArtifacts": [
    {
      "classification": "supporting",
      "relativePath": "benchmarks/regulatory_goldset/README.md",
      "role": "regulatory benchmark corpus guide",
      "sha256": "3da4d18c8a96049148b26bcd17f37e14e853481b3974e21b4ab8a8dcd9baef14"
    },
    {
      "classification": "supporting",
      "relativePath": "benchmarks/regulatory_goldset/sources.lock.json",
      "role": "regulatory gold-set source lock",
      "sha256": "ba24143cfe7ddd976779d7c60d24754b35f8ecf0d361e15c8ad247e488af337b"
    },
    {
      "classification": "supporting",
      "relativePath": "benchmarks/regulatory_goldset/fetched.lock.json",
      "role": "regulatory gold-set fetch lock",
      "sha256": "949db5491f40406ab4a0fc185952795bb88f1243ac5c4a3ead1b4fda7661ddca"
    },
    {
      "classification": "supporting",
      "relativePath": "benchmarks/regulatory_goldset/regulatory_goldset_scorecard.json",
      "role": "regulatory gold-set scorecard",
      "sha256": "212987469243e7b32a06f41cdab74c21b931f4540b12ab6a492baeff6dcd967a"
    },
    {
      "classification": "supporting",
      "relativePath": "benchmarks/regulatory_goldset/regulatory_goldset_summary.md",
      "role": "regulatory gold-set benchmark summary",
      "sha256": "9bb0eb45eb571d57a30622665b8caeeaaca0e31114edf83554facbe11083d944"
    },
    {
      "classification": "supporting",
      "relativePath": "benchmarks/regulatory_goldset/regulatory_goldset_audit_manifest.json",
      "role": "regulatory gold-set audit manifest",
      "sha256": "21af57a4b41416ab79cfa86bd58c4582f5834218adad033b8c4b3bb65967931e"
    },
    {
      "classification": "supporting",
      "relativePath": "docs/architecture/capability_matrix.md",
      "role": "human-readable capability guide",
      "sha256": "613dee4fc32b42500e1b353e8f989ea90f37b1b47b7dd695f8af130be98b1a94"
    },
    {
      "classification": "supporting",
      "relativePath": "docs/architecture/mcp_payload_conventions.md",
      "role": "payload contract reference",
      "sha256": "dcab1eb70ba9dfa5c5d3ce7120efc493f856786b0eac6187050588393dedc901"
    },
    {
      "classification": "supporting",
      "relativePath": "docs/architecture/exposure_led_ngra_role.md",
      "role": "exposure-led NGRA boundary guide",
      "sha256": "782b28c3770556b5d724f75e5135104be15faa4ce3c5023fb4676c9d6ed855f8"
    },
    {
      "classification": "supporting",
      "relativePath": "docs/architecture/toxmcp_suite_index.md",
      "role": "cross-service suite routing guide",
      "sha256": "60ff697103db15261b2568e78a7206666ec442022389991ba32789f5f03ffb65"
    },
    {
      "classification": "supporting",
      "relativePath": "docs/architecture/release_bundle_manifest.json",
      "role": "whole release bundle hash inventory",
      "sha256": "445bf2f549166158d760130a3fac86c82cc2b6d18d1945eb600b60d03c7b7604"
    },
    {
      "classification": "supporting",
      "relativePath": "docs/hardening_migration_notes.md",
      "role": "hardening migration notes",
      "sha256": "7cb8c35e428fd1a521bd3c7dccd9ad5055389a547390568c8b431147badd1463"
    },
    {
      "classification": "supporting",
      "relativePath": "docs/pbpk_model_onboarding_checklist.md",
      "role": "PBPK model onboarding checklist",
      "sha256": "c3ac775a33d357fceac2d74ecd65d1e7d9f3dafa2166fa71f969217b02d56185"
    },
    {
      "classification": "supporting",
      "relativePath": "docs/github_publication_checklist.md",
      "role": "publication checklist",
      "sha256": "4373065f37f06aa8833032a2440c85fe09991e27e64bf0df9813a66cc4d242c6"
    },
    {
      "classification": "supporting",
      "relativePath": "docs/pbk_reviewer_signoff_checklist.md",
      "role": "PBK reviewer sign-off checklist",
      "sha256": "12c8ff065ae36a0ae1f3a94b635d6635ad2b237ecf4755eb2ab2a457dccb336c"
    },
    {
      "classification": "supporting",
      "relativePath": "docs/post_release_audit_plan.md",
      "role": "post-release audit plan",
      "sha256": "cfedfabd7a0943f94b8afba4d2d0f9b85c8b9225f955bea7e3c331bd316583f5"
    },
    {
      "classification": "supporting",
      "relativePath": "schemas/README.md",
      "role": "schema usage guide",
      "sha256": "2f58bea343ec1a49d9c25dbaadc3d36bfa87cebb483f280e776034d0927f4339"
    },
    {
      "classification": "supporting",
      "relativePath": "scripts/check_distribution_artifacts.py",
      "role": "distribution artifact validation script",
      "sha256": "12934c81c14241f6fb28705c97e9eb443e29c75b5c71005cc0dbb394c57f6084"
    },
    {
      "classification": "supporting",
      "relativePath": "scripts/check_release_metadata.py",
      "role": "release metadata consistency check",
      "sha256": "971bf6472a31e184ac1e55fc17886a69154dd83ac9adb7e1cfef0579ebaf896b"
    },
    {
      "classification": "supporting",
      "relativePath": "scripts/check_installed_package_contract.py",
      "role": "installed package contract validation script",
      "sha256": "e63b48f3f0b7d0f5093f31f157e1b656c62a207b23021f3dd127801094a177ea"
    },
    {
      "classification": "supporting",
      "relativePath": "scripts/check_runtime_contract_env.py",
      "role": "contract dependency preflight script",
      "sha256": "82cbd13b4c7c4fef29b06cac4d9552f7db236985c1e7c348391e7f929b35d9a0"
    },
    {
      "classification": "supporting",
      "relativePath": "scripts/release_readiness_check.py",
      "role": "live release readiness gate",
      "sha256": "f35f5b7fcb4425063b44d4070cb58d4a225b4f0538b5df2546e65690afdbe4ea"
    },
    {
      "classification": "supporting",
      "relativePath": "scripts/wait_for_runtime_ready.py",
      "role": "runtime readiness probe",
      "sha256": "fa18ce884ba790f7d208fde156709b2735e4678e68dc75461a4cbe04569364be"
    },
    {
      "classification": "supporting",
      "relativePath": "scripts/workspace_model_smoke.py",
      "role": "workspace live smoke script",
      "sha256": "c9f201b0958028473a5434a8704130492021f7fffc8cb42e28b3b9d357257684"
    },
    {
      "classification": "supporting",
      "relativePath": "scripts/generate_contract_artifacts.py",
      "role": "contract artifact generator",
      "sha256": "85b0d19cda74b3bce4cbc3cc0f9690ade47ae6e3233245d72cf9af51120b7a76"
    },
    {
      "classification": "supporting",
      "relativePath": "scripts/generate_regulatory_goldset_audit.py",
      "role": "regulatory gold-set audit generator",
      "sha256": "ef244652dad5862ad46c25e1dd6b844a148389dcf7697c242577b3b268e6a0e2"
    },
    {
      "classification": "supporting",
      "relativePath": "src/mcp_bridge/trust_surface.py",
      "role": "thin-client trust-surface contract helper",
      "sha256": "4f969e87ef43bc504d51e41b83d1ae0ab536f26d2402e20f6c0484fc86773f21"
    },
    {
      "classification": "supporting",
      "relativePath": "src/mcp_bridge/benchmarking/regulatory_goldset.py",
      "role": "regulatory gold-set benchmark helper",
      "sha256": "6760efa0d01df3e79250c095d6d07d59e2bff3dd3868f8f0740728dc1eaa6420"
    },
    {
      "classification": "supporting",
      "relativePath": "tests/test_release_readiness_script.py",
      "role": "release readiness regression test",
      "sha256": "09c9cfd55b9f7a24d2aa4c9d22d77b8a85c87fa413e2144a5ad3008b73ac2a2d"
    },
    {
      "classification": "supporting",
      "relativePath": "tests/test_regulatory_goldset_analysis.py",
      "role": "regulatory gold-set analysis regression test",
      "sha256": "54e6d77912b949efdd2c5f029cb37e7322f3852b5390e6a5349c4bf3d0b790f2"
    },
    {
      "classification": "supporting",
      "relativePath": "tests/test_trust_surface.py",
      "role": "trust-surface contract regression test",
      "sha256": "f431221584bffa69523fd5bd08f12038228ca248fadbe47a2c7ea5e967b7f243"
    },
    {
      "classification": "supporting",
      "relativePath": "tests/test_runtime_security_live_stack.py",
      "role": "live runtime security regression test",
      "sha256": "671dca50573876e58f3c94159d1900aaba4c9a8c472c397e5fe834fd5799ba3b"
    },
    {
      "classification": "supporting",
      "relativePath": "tests/test_model_discovery_live_stack.py",
      "role": "live model discovery regression test",
      "sha256": "5bf7cbc3bcbd50ea95f118ccf53df5c2fc3153b1eee1c7f08786d6f5a866b988"
    },
    {
      "classification": "supporting",
      "relativePath": "tests/test_oecd_live_stack.py",
      "role": "live OECD workflow regression test",
      "sha256": "d846d1a7f949b7621a088bff0fe363226aebd451ec26e363b8d0ed499a9370bd"
    }
  ]
}
"""

_RELEASE_BUNDLE_MANIFEST_JSON = r"""
{
  "bundleSha256": "f640e7189febba06d37eefd194eed39f75537fdc9c72ff65808fe35fcd9f5325",
  "contractVersion": "pbpk-mcp.v1",
  "fileCount": 451,
  "files": [
    {
      "group": "root",
      "relativePath": ".dockerignore",
      "sha256": "972e5269292a5b841cbc919bca861a2e35f655c9dfb30af6edecb5cb246a00dd",
      "sizeBytes": 191
    },
    {
      "group": "root",
      "relativePath": ".env.example",
      "sha256": "d0320ed51cb704ce973a2f05539244c5bd26fa7526430346de122318886c7c35",
      "sizeBytes": 3913
    },
    {
      "group": "root",
      "relativePath": ".gitignore",
      "sha256": "797bf92e70a43c491385e066a45a490bffa1af34aea760f086970354bc794584",
      "sizeBytes": 885
    },
    {
      "group": "root",
      "relativePath": "CHANGELOG.md",
      "sha256": "e6bb690ebfd5f9e7f9890992565976af43af318939f85a9f76e1392d102546fb",
      "sizeBytes": 28902
    },
    {
      "group": "root",
      "relativePath": "CODE_OF_CONDUCT.md",
      "sha256": "d8d33f5302c9e29f79a0d7251963ab96cfa4dc2c5ac08f2639531eb38d3bd453",
      "sizeBytes": 851
    },
    {
      "group": "root",
      "relativePath": "CONTRIBUTING.md",
      "sha256": "1ff6a239f04fd7671a5075aa2a9fc52fe71381f1d1f9719de42331dfe68d4594",
      "sizeBytes": 3433
    },
    {
      "group": "root",
      "relativePath": "LICENSE",
      "sha256": "63145120ee00b23a582679276e00d8815f992bfc188341490e310eb872b30a59",
      "sizeBytes": 9156
    },
    {
      "group": "root",
      "relativePath": "MANIFEST.in",
      "sha256": "7744bff9506c94fe6986a14c1ae26f9ecf777b65409811bb1c2b5a93c89ea2fd",
      "sizeBytes": 2815
    },
    {
      "group": "root",
      "relativePath": "Makefile",
      "sha256": "83732d6f910050ac11ad9ba483771ddab43a72af70a0e88029db86e949cda999",
      "sizeBytes": 8308
    },
    {
      "group": "root",
      "relativePath": "README.md",
      "sha256": "5650a713a7d501f773b74fbd0af878d57b2dd7623ccbfc1a7b996b1fa1ff0b66",
      "sizeBytes": 61069
    },
    {
      "group": "root",
      "relativePath": "SECURITY.md",
      "sha256": "68caf30aeb8889be9ac68579a18eeab31bb9801a2eddb1d11e67e2713c5baadc",
      "sizeBytes": 1415
    },
    {
      "group": "root",
      "relativePath": "docker-compose.celery.yml",
      "sha256": "1b67d7d748d8121048bd230a9fe792ee3644cba260fd7143bcba2b5789e0b6b1",
      "sizeBytes": 2202
    },
    {
      "group": "root",
      "relativePath": "docker-compose.hardened.yml",
      "sha256": "7cdebdfa6ae19840b31d5e6dd5b57d38a3f175839442236ea839e282ce18e51c",
      "sizeBytes": 1923
    },
    {
      "group": "root",
      "relativePath": "docker-compose.overlay.yml",
      "sha256": "0cb751421608bf384dcc68c58f40abbbd8a94391290c68d6b9d3e1e174cf8a69",
      "sizeBytes": 650
    },
    {
      "group": "root",
      "relativePath": "docker-compose.s3-audit-smoke.yml",
      "sha256": "0550afe637c1084099fd69c2a95f337eda74fe98ec8976c81fa5dd2b8dba8708",
      "sizeBytes": 2361
    },
    {
      "group": "root",
      "relativePath": "docker-compose.secure.yml",
      "sha256": "2dc8c0132a3de475bd82dd1ede87a1dc484b51f8f4287b4c540a438f2ad6d942",
      "sizeBytes": 2177
    },
    {
      "group": "root",
      "relativePath": "pyproject.toml",
      "sha256": "4c5763399f1362cdece25781812f1ba5735771a8a782f88a7e5da2e1a4470744",
      "sizeBytes": 3088
    },
    {
      "group": "root",
      "relativePath": "uv.lock",
      "sha256": "4ee979bbfb71537b24f75f20fd6354059e6d6dd4f4270018093fee44576c0cc1",
      "sizeBytes": 843222
    },
    {
      "group": "root",
      "relativePath": "v0.3.4.md",
      "sha256": "840a858c5abdc942c540af2876612311d6939d269218cdaeb81af8802ba27c09",
      "sizeBytes": 2339
    },
    {
      "group": "governance",
      "relativePath": ".github/CODEOWNERS",
      "sha256": "74e831fc8112e5d6607108985dc10af8adb563d81ce7284b7e1b42a80be23d4d",
      "sizeBytes": 71
    },
    {
      "group": "governance",
      "relativePath": ".github/pull_request_template.md",
      "sha256": "ca53dc2bc45ecb1c2fdae13b8e34e1e631802764aeb9c54ddc6329b3cf8d258b",
      "sizeBytes": 671
    },
    {
      "group": "governance",
      "relativePath": ".github/ISSUE_TEMPLATE/bug_report.md",
      "sha256": "7d37b7a69995b20fe64f57b1a387a3ebcc383058a8ef6d63d6c2d31a1509b95b",
      "sizeBytes": 765
    },
    {
      "group": "governance",
      "relativePath": ".github/ISSUE_TEMPLATE/docs_or_reviewability.md",
      "sha256": "d9eec1ad1693aa02255a4e182c3029c19b3705352f6b5783997693addb59bd57",
      "sizeBytes": 606
    },
    {
      "group": "governance",
      "relativePath": ".github/workflows/ci.yml",
      "sha256": "51b9e05ff846ea87512227b8ddec9d894e6db72aea205db487c2a3d5816cf7a3",
      "sizeBytes": 4489
    },
    {
      "group": "governance",
      "relativePath": ".github/workflows/dependency-audit.yml",
      "sha256": "c985a6a7fbdc14f9eafacfa81a74b3ab0c0fde789842bd3dd16ed59a5b96eb23",
      "sizeBytes": 1120
    },
    {
      "group": "governance",
      "relativePath": ".github/workflows/model-smoke.yml",
      "sha256": "6b75fdef970f22d5cfd9495b3080b6216490fc67549c84e9ce648f4ff96c2caf",
      "sizeBytes": 2647
    },
    {
      "group": "governance",
      "relativePath": ".github/workflows/release-artifacts.yml",
      "sha256": "47a7fb06da5b0a6ad1868c76b228a17721ea2a1fcd171bd6b64564dcb69649ec",
      "sizeBytes": 1667
    },
    {
      "group": "governance",
      "relativePath": ".github/workflows/sdk2-transport.yml",
      "sha256": "4307a7713942225525a2c98240d8032cefb44a8a37f91680869e0f49e69e24c1",
      "sizeBytes": 3822
    },
    {
      "group": "governance",
      "relativePath": ".github/workflows/semgrep.yml",
      "sha256": "9d5c44cf33328d6395c19c26607499bfe0d28d307a2aca8ffffb73fd194fdbbe",
      "sizeBytes": 480
    },
    {
      "group": "root",
      "relativePath": "assets/pbpk-tissue-exposure.svg",
      "sha256": "5a3428c383cc947979616c537fae3a20aab5465d8ff41dda4433322208eb95e5",
      "sizeBytes": 25445
    },
    {
      "group": "root",
      "relativePath": "benchmarks/regulatory_goldset/.gitignore",
      "sha256": "86532d2a1590a157435fe3c5bde20ea6f64aba8bfbf694858b6de8c48d702a0e",
      "sizeBytes": 22
    },
    {
      "group": "root",
      "relativePath": "benchmarks/regulatory_goldset/README.md",
      "sha256": "3da4d18c8a96049148b26bcd17f37e14e853481b3974e21b4ab8a8dcd9baef14",
      "sizeBytes": 3890
    },
    {
      "group": "root",
      "relativePath": "benchmarks/regulatory_goldset/fetched.lock.json",
      "sha256": "949db5491f40406ab4a0fc185952795bb88f1243ac5c4a3ead1b4fda7661ddca",
      "sizeBytes": 26593
    },
    {
      "group": "root",
      "relativePath": "benchmarks/regulatory_goldset/regulatory_goldset_audit_manifest.json",
      "sha256": "21af57a4b41416ab79cfa86bd58c4582f5834218adad033b8c4b3bb65967931e",
      "sizeBytes": 24492
    },
    {
      "group": "root",
      "relativePath": "benchmarks/regulatory_goldset/regulatory_goldset_scorecard.json",
      "sha256": "212987469243e7b32a06f41cdab74c21b931f4540b12ab6a492baeff6dcd967a",
      "sizeBytes": 84980
    },
    {
      "group": "root",
      "relativePath": "benchmarks/regulatory_goldset/regulatory_goldset_summary.md",
      "sha256": "9bb0eb45eb571d57a30622665b8caeeaaca0e31114edf83554facbe11083d944",
      "sizeBytes": 8415
    },
    {
      "group": "root",
      "relativePath": "benchmarks/regulatory_goldset/sources.lock.json",
      "sha256": "ba24143cfe7ddd976779d7c60d24754b35f8ecf0d361e15c8ad247e488af337b",
      "sizeBytes": 4225
    },
    {
      "group": "container",
      "relativePath": "docker/pbpk-seccomp.json",
      "sha256": "9b6ac2041fc9e582fab44fff3535e080207d2a960ffe0566ab3680b04a9be401",
      "sizeBytes": 8084
    },
    {
      "group": "container",
      "relativePath": "docker/runtime-refresh.Dockerfile",
      "sha256": "e4994e1a9aea205d009ca48abfb0f1c9e4816bf61c9600fa73e72f596bfa7235",
      "sizeBytes": 982
    },
    {
      "group": "container",
      "relativePath": "docker/rxode2-worker.Dockerfile",
      "sha256": "df5dc72543840410c9b0bcc66f6332169269e6bd94f0e6d5979a69c632b4ec4e",
      "sizeBytes": 2794
    },
    {
      "group": "documentation",
      "relativePath": "docs/github_branch_protection.md",
      "sha256": "a5ba0c3f74f201b215e5bedd019c7402a7f70b84c03652b27a6112f03fa4c062",
      "sizeBytes": 1900
    },
    {
      "group": "documentation",
      "relativePath": "docs/github_publication_checklist.md",
      "sha256": "4373065f37f06aa8833032a2440c85fe09991e27e64bf0df9813a66cc4d242c6",
      "sizeBytes": 5608
    },
    {
      "group": "documentation",
      "relativePath": "docs/hardening_migration_notes.md",
      "sha256": "7cb8c35e428fd1a521bd3c7dccd9ad5055389a547390568c8b431147badd1463",
      "sizeBytes": 5359
    },
    {
      "group": "documentation",
      "relativePath": "docs/pbk_reviewer_signoff_checklist.md",
      "sha256": "12c8ff065ae36a0ae1f3a94b635d6635ad2b237ecf4755eb2ab2a457dccb336c",
      "sizeBytes": 3372
    },
    {
      "group": "documentation",
      "relativePath": "docs/pbpk_model_onboarding_checklist.md",
      "sha256": "c3ac775a33d357fceac2d74ecd65d1e7d9f3dafa2166fa71f969217b02d56185",
      "sizeBytes": 5727
    },
    {
      "group": "documentation",
      "relativePath": "docs/post_release_audit_plan.md",
      "sha256": "cfedfabd7a0943f94b8afba4d2d0f9b85c8b9225f955bea7e3c331bd316583f5",
      "sizeBytes": 2831
    },
    {
      "group": "documentation",
      "relativePath": "docs/release_readiness.md",
      "sha256": "414cbf83e312b4d7a917548de00518f9267a4b43db651878f5ba42d677ee9b06",
      "sizeBytes": 3892
    },
    {
      "group": "documentation",
      "relativePath": "docs/adr/0001-audit-storage-boundary.md",
      "sha256": "cd8ca8f330ef911cd0c4b4cd6087323e85dc136247a4f77c9dd81871d0646666",
      "sizeBytes": 1933
    },
    {
      "group": "documentation",
      "relativePath": "docs/architecture/capability_matrix.json",
      "sha256": "bdc2169d99343f38c5a7dea91306d46704104d488442e4161812dfb63ac6da03",
      "sizeBytes": 4092
    },
    {
      "group": "documentation",
      "relativePath": "docs/architecture/capability_matrix.md",
      "sha256": "613dee4fc32b42500e1b353e8f989ea90f37b1b47b7dd695f8af130be98b1a94",
      "sizeBytes": 2783
    },
    {
      "group": "documentation",
      "relativePath": "docs/architecture/dual_backend_pbpk_mcp.md",
      "sha256": "d229f2c7fcd15367b7d71a31c04256f24075e4082bd609d68324dd1a44658c11",
      "sizeBytes": 19575
    },
    {
      "group": "documentation",
      "relativePath": "docs/architecture/exposure_led_ngra_role.md",
      "sha256": "782b28c3770556b5d724f75e5135104be15faa4ce3c5023fb4676c9d6ed855f8",
      "sizeBytes": 4612
    },
    {
      "group": "documentation",
      "relativePath": "docs/architecture/mcp_payload_conventions.md",
      "sha256": "dcab1eb70ba9dfa5c5d3ce7120efc493f856786b0eac6187050588393dedc901",
      "sizeBytes": 18842
    },
    {
      "group": "documentation",
      "relativePath": "docs/architecture/ospsuite_population_feasibility.md",
      "sha256": "5e9ced2e8fff2afb17473a7231c587599bbddf505017307b21661d8ed22d6988",
      "sizeBytes": 2247
    },
    {
      "group": "documentation",
      "relativePath": "docs/architecture/sensitivity_v2.md",
      "sha256": "5340acad459c247e6c968e42a5139eb0ea1e35af92b3f5e0a9a27795d8083658",
      "sizeBytes": 2619
    },
    {
      "group": "documentation",
      "relativePath": "docs/architecture/toxmcp_suite_index.md",
      "sha256": "60ff697103db15261b2568e78a7206666ec442022389991ba32789f5f03ffb65",
      "sizeBytes": 3300
    },
    {
      "group": "documentation",
      "relativePath": "docs/deployment/runtime_patch_flow.md",
      "sha256": "25d04c5050d5295140d1bb598df39a1c344066d5ea3eea70b0eaf58f2489a2d5",
      "sizeBytes": 9501
    },
    {
      "group": "documentation",
      "relativePath": "docs/deployment/rxode2_worker_image.md",
      "sha256": "daa2d9d531663abe5de8559fada45c98c251f3fdd150a1d6c62ea5dbd437f219",
      "sizeBytes": 4854
    },
    {
      "group": "documentation",
      "relativePath": "docs/deployment/s3_object_lock_audit.md",
      "sha256": "72f109d2e7d7fdd11190bd987ea9cc5e3aef439f116c0fc064e478ccaead0ed3",
      "sizeBytes": 3609
    },
    {
      "group": "documentation",
      "relativePath": "docs/governance/adr/0001-track-b-scientific-invariants-gate.md",
      "sha256": "217798dd0bf198f43ad89c0ae31a6dc98f03680cb8c73624dcc98fa7074540e6",
      "sizeBytes": 8550
    },
    {
      "group": "documentation",
      "relativePath": "docs/integration_guides/ospsuite_profile_sidecars.md",
      "sha256": "54853315597bd943b454eaaf4a43299683c8df4962898bed5be4999b47157f24",
      "sizeBytes": 6153
    },
    {
      "group": "documentation",
      "relativePath": "docs/integration_guides/parameter_table_bundles.md",
      "sha256": "82a258a35db32a4b5e7fa15177510af0f593e8fa0756eea425f2e3b411d7fcd6",
      "sizeBytes": 5055
    },
    {
      "group": "documentation",
      "relativePath": "docs/integration_guides/performance_evidence_bundles.md",
      "sha256": "5d217cf711892ce068e2d51e15a9b4462cd2c6d54f19568f6789145d9920d2e0",
      "sizeBytes": 8081
    },
    {
      "group": "documentation",
      "relativePath": "docs/integration_guides/rxode2_adapter.md",
      "sha256": "8bd9ec9a6d04d31d78e0d52a492a026a0954645cc18bdcab533ab337940cf4a0",
      "sizeBytes": 11883
    },
    {
      "group": "documentation",
      "relativePath": "docs/integration_guides/uncertainty_evidence_bundles.md",
      "sha256": "1627966c2fb0563e2414b9e41f486d736084113fd8e5649cb30455488ebf7801",
      "sizeBytes": 5649
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/contracts/openapi.json",
      "sha256": "ca5d9a999e4958c878b795b45f8498acad758a8a25fe160188129a3b4ac94b86",
      "sizeBytes": 103864
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/calculate_pk_parameters-request.json",
      "sha256": "53bc6546fecbc109503114d5f6d4116662029cb3e9a7412d87350b4b68ddf1ce",
      "sizeBytes": 549
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/calculate_pk_parameters-response.json",
      "sha256": "6f74f7e0e094f24e89c47568a7e6d8a49e731b8d3faf99380a6860fcb78a8bbe",
      "sizeBytes": 3829
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/cancel_job-request.json",
      "sha256": "38087c662de0e590325e7a27d6fa0deb51bd00b0a2ef2a21d261fcfbefe29a95",
      "sizeBytes": 284
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/cancel_job-response.json",
      "sha256": "40dd3e67d820a36d8651dc28c548a1f08567940075af9c4d90f1feb66ebe5bcc",
      "sizeBytes": 340
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/discover_models-request.json",
      "sha256": "512cf5053040f4135baf995eacbae45e23ed1a2463d8cb85227db74a05519ea9",
      "sizeBytes": 808
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/discover_models-response.json",
      "sha256": "863fbaf60dbcda0a2286d4a6abd16c3730d55fa631de27ad1c172bdea8dccef7",
      "sizeBytes": 4563
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/export_oecd_report-request.json",
      "sha256": "4199086589f008ee4349f38811cee0ced8222033db1317221bca8c86ecddb425",
      "sizeBytes": 847
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/export_oecd_report-response.json",
      "sha256": "f454196b03c3081d1778560c242f7beed26763b0ecbb00a46ac97187f382d284",
      "sizeBytes": 1568
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/get_job_status-request.json",
      "sha256": "46e5bc645478335701270a57c5da4008fe55c0ba688638eeef9e15f9bb03b6d4",
      "sizeBytes": 299
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/get_job_status-response.json",
      "sha256": "e4c56f74273c647ed2801ca5bde0a13341f34423130ec08f57a016e2b60c8831",
      "sizeBytes": 5481
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/get_parameter_value-request.json",
      "sha256": "7f3a3600f53e2e732df1ef3e6dc6dbd804b91dd994853bf9274d179cabd16139",
      "sizeBytes": 460
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/get_parameter_value-response.json",
      "sha256": "1444cec6cbe77ccec792d9488597573e230799801647228aafb0e8ab0e6bface",
      "sizeBytes": 1405
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/get_population_results-request.json",
      "sha256": "a83920edef8ed8832427e000626fe3ade4ae5352b8f2f3f62fb810a8793aab9d",
      "sizeBytes": 223
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/get_population_results-response.json",
      "sha256": "f7a7020ed2d09acb7ca0c8a330cfbc59a1c06744c8cd953b45e0fed3eb7f99bb",
      "sizeBytes": 3220
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/get_results-request.json",
      "sha256": "8334a906b4ad83ee61c0caec3c771b629a5ad320f4e47fb65429040fb8d98435",
      "sizeBytes": 213
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/get_results-response.json",
      "sha256": "a99e5213a855c30652506c9f9614d606f74564515815f780843516be4647da9d",
      "sizeBytes": 1683
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/ingest_external_pbpk_bundle-request.json",
      "sha256": "f42bffd5b82818a3337a1c7ac93434a279afc94238eb6d525322ed07932722e2",
      "sizeBytes": 3549
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/ingest_external_pbpk_bundle-response.json",
      "sha256": "b7d994d11d8e30887a5e7b385ae2e9cdfcbdd137f68cf9d5ae97e14d5c9c0b45",
      "sizeBytes": 687
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/list_parameters-request.json",
      "sha256": "4ed8c6e1000ee09fe407e6c22e4cb5d38bd6a3e9303ad8f2c84aa4cb9928ffb7",
      "sizeBytes": 526
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/list_parameters-response.json",
      "sha256": "8b9adf0a7dd87fbe0c738fe8ce90262ddd43cc8821e71ab0b3ee75df7069a7c8",
      "sizeBytes": 249
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/load_simulation-request.json",
      "sha256": "197fbd57ae6ceb69cd34f48a743c5efdce93fade2da930aa644f3422debd4ac6",
      "sizeBytes": 520
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/load_simulation-response.json",
      "sha256": "9ed7b601da30445eeb003e88f300434bc47f9a0a85bb62c3c1fc6fc6fdd606db",
      "sizeBytes": 3053
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/run_parameter_consistency_check-request.json",
      "sha256": "a47fafb72178d9d24583f21271a2dc4a0d13b963a98b30b4e841603947edef1a",
      "sizeBytes": 263
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/run_parameter_consistency_check-response.json",
      "sha256": "bd706d36fb31ba12ee4ef342ecb9ab7af6d8e67cf8ee83f24ac8938bddb1f978",
      "sizeBytes": 1031
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/run_population_simulation-request.json",
      "sha256": "481138e4899a2af49f16808d923561d7fa151096ad4f728ddba4ad4007495e1e",
      "sizeBytes": 2568
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/run_population_simulation-response.json",
      "sha256": "665e8dc109ca3ed3988f603685afecc3f25cf170973ed9f7ff6ad43a131bb91b",
      "sizeBytes": 679
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/run_sensitivity_analysis-request.json",
      "sha256": "b9d08583f1e14eeee447f60266c28edb10d36d9b11c15a37a3fdafe3df448b55",
      "sizeBytes": 2928
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/run_sensitivity_analysis-response.json",
      "sha256": "8b42ee6faf2b9ca44b2527e758939b33beead1dc0f7bc2d1af08ccd973d52302",
      "sizeBytes": 1185
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/run_simulation-request.json",
      "sha256": "ff03a7cefeeee0d92ff622e7e955a496ae04c29a309856916aa83a5285ea3308",
      "sizeBytes": 1015
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/run_simulation-response.json",
      "sha256": "8b245623a4a09ab8b9f30ad0961b7e9124005601ab5e133f6f3e166b774f4e7a",
      "sizeBytes": 664
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/run_verification_checks-request.json",
      "sha256": "205175d9fd5ff698008e88873465a92e0dbca06f0a31911d6685160ffce69f8f",
      "sizeBytes": 749
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/run_verification_checks-response.json",
      "sha256": "870f4636a6f284db733437882a06153aca3d036b6b4d2cd869e83d0a32ed8cf5",
      "sizeBytes": 2342
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/set_parameter_value-request.json",
      "sha256": "41460671bc3d43af3f1452af273a0f19846078f62c736bae924eae229b2edf38",
      "sizeBytes": 1118
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/set_parameter_value-response.json",
      "sha256": "b3d388d4b90e8192c77608468283eaf12a6f5e7b5c016c63d5c7fb3ca274b26b",
      "sizeBytes": 2326
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/validate_model_manifest-request.json",
      "sha256": "a70aa3370b9b613b03649361d16070e313640605d64288110c13c3b874c2dd43",
      "sizeBytes": 221
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/validate_model_manifest-response.json",
      "sha256": "8edf8a60261baf85ef3209e2d084858b97d260b4ec3912117e96b01ca029a4d3",
      "sizeBytes": 862
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/validate_simulation_request-request.json",
      "sha256": "ee45460b69048dadcf9c5f1e3c20af31027a743f9fbb7b54cbe123a90f4cf2f2",
      "sizeBytes": 556
    },
    {
      "group": "documentation",
      "relativePath": "docs/mcp-bridge/reference/schemas/validate_simulation_request-response.json",
      "sha256": "7e86c74c494ce72478599dc6108469d084ecaedf496d795faf0294f4ee541225",
      "sizeBytes": 2272
    },
    {
      "group": "documentation",
      "relativePath": "docs/releases/v0.2.0.md",
      "sha256": "215480cd86234f2814ea69048fed36cbe0f10868693d24fe3bdc4b255d0acdce",
      "sizeBytes": 2847
    },
    {
      "group": "documentation",
      "relativePath": "docs/releases/v0.2.1.md",
      "sha256": "26621b1c5f33eac681d2feb9ef09cbb4e028dcf80d5e6aef60c83dcf8d170326",
      "sizeBytes": 1463
    },
    {
      "group": "documentation",
      "relativePath": "docs/releases/v0.2.2.md",
      "sha256": "53bee37d11dfe7225644f612fa00ff80e363d1c6ad9e5544c079bf164b14386f",
      "sizeBytes": 3047
    },
    {
      "group": "documentation",
      "relativePath": "docs/releases/v0.2.3.md",
      "sha256": "d1bbffe9959df7058764a60d589af660bf32469d9ff7dd2e00620f0a85bbec06",
      "sizeBytes": 1720
    },
    {
      "group": "documentation",
      "relativePath": "docs/releases/v0.2.4.md",
      "sha256": "54b77ec32e1e53995335d242f8ebeb775b8790976463a4be1de8d02e9c8db59f",
      "sizeBytes": 3080
    },
    {
      "group": "documentation",
      "relativePath": "docs/releases/v0.3.0.md",
      "sha256": "4f3c93838d27cc42ae24f46a4548ee5d9aa3355f1465ae2ecddeb5ea83fa9ab3",
      "sizeBytes": 3225
    },
    {
      "group": "documentation",
      "relativePath": "docs/releases/v0.3.1.md",
      "sha256": "46ba36a2b5266b48c2fa1eea3957b5b5046f5422368530ebf6b6a66383f3ba15",
      "sizeBytes": 3298
    },
    {
      "group": "documentation",
      "relativePath": "docs/releases/v0.3.3.md",
      "sha256": "374b8a2b53012acb969778a9d25c1f52faba34e276e6b59aa495db319ac83068",
      "sizeBytes": 2199
    },
    {
      "group": "documentation",
      "relativePath": "docs/releases/v0.3.5.md",
      "sha256": "5a8e179425d42a8d62f5ee2bf748cc8ae7ca8b996406e3ef40e550ed34ba8d4e",
      "sizeBytes": 2635
    },
    {
      "group": "documentation",
      "relativePath": "docs/releases/v0.4.0.md",
      "sha256": "fc1ae6194fba91e39b586c4de1105a3130b606e8573d9cb230c9a462408530d9",
      "sizeBytes": 3891
    },
    {
      "group": "documentation",
      "relativePath": "docs/releases/v0.4.1.md",
      "sha256": "658d7a25178aa0dddfc0bd4c5e1dd24f9b4fc26186f8aa741752c83555c5912c",
      "sizeBytes": 2336
    },
    {
      "group": "documentation",
      "relativePath": "docs/releases/v0.4.2.md",
      "sha256": "fa0d6eb9eeabbf715bb673a2fd43bc057d479e9be7ff5d29c9f2cbd3fde46108",
      "sizeBytes": 1884
    },
    {
      "group": "documentation",
      "relativePath": "docs/releases/v0.4.3.md",
      "sha256": "48265243ab0123bcc3b12b270492bdaa98ae4a73de8d43adb704ac329b68ca95",
      "sizeBytes": 2974
    },
    {
      "group": "documentation",
      "relativePath": "docs/releases/v0.4.4.md",
      "sha256": "48e46738522bebe16865dfd955e68a6fb6466e8a3d691724c013b36cb8e4f647",
      "sizeBytes": 3756
    },
    {
      "group": "documentation",
      "relativePath": "docs/releases/v0.5.0.md",
      "sha256": "fb0c7ca95ec16dfdc565953f324df2858f13e29f32a3a17f36f1db6923180adf",
      "sizeBytes": 4045
    },
    {
      "group": "documentation",
      "relativePath": "docs/releases/v0.5.1.md",
      "sha256": "e377f724831ae1bcc8f084e4a4921a3a1e6ce46ce51a86f484f4bfbf378baea3",
      "sizeBytes": 1151
    },
    {
      "group": "documentation",
      "relativePath": "docs/security/hardening_baseline.md",
      "sha256": "2f72b4b22333f3a2347f6fa809ee2093b3b948acf4432f589c39eee9b0645fb2",
      "sizeBytes": 5142
    },
    {
      "group": "root",
      "relativePath": "examples/parameter_table_bundle.template.json",
      "sha256": "aab70959a1d5a5d86b27d0d78ca450c9774331926dda7d21ae2878c9635f62ee",
      "sizeBytes": 2567
    },
    {
      "group": "root",
      "relativePath": "examples/performance_evidence_bundle.template.json",
      "sha256": "dc5d8d4cd09b801f6edd8656cb3ed6838893df5120517bd373e2d90e0c44f134",
      "sizeBytes": 3632
    },
    {
      "group": "root",
      "relativePath": "examples/uncertainty_evidence_bundle.template.json",
      "sha256": "8acb3b54c24d447d237255acc20fb115b46d7fdf385ddd14c68e850f3246985d",
      "sizeBytes": 2402
    },
    {
      "group": "root",
      "relativePath": "governance/__init__.py",
      "sha256": "d3be7a0bf15ba98039be6c5d5ac80b70a84933f9dbed68a0b5d07a39e951db1e",
      "sizeBytes": 69
    },
    {
      "group": "root",
      "relativePath": "governance/errors.py",
      "sha256": "148574709142d314fbd1c06ff55f818403fb8783c250f677878d3af400a568dd",
      "sizeBytes": 3877
    },
    {
      "group": "root",
      "relativePath": "governance/project_to_spine.py",
      "sha256": "a20897912f0189cb4d030bce5d6b9d8c1b825271a0247aaa493debefb9ceb613",
      "sizeBytes": 16523
    },
    {
      "group": "root",
      "relativePath": "governance/source_contract.py",
      "sha256": "98637bf0d01f13b4053ca04d7375fbe5c25cc10294bce4aa19bfcf7b13e61ad2",
      "sizeBytes": 11730
    },
    {
      "group": "root",
      "relativePath": "governance/spine_bridge.py",
      "sha256": "fad5f2bb5660d8efdc008cc043c6cfb7a975aabf4e92f067dbc3328c0b6a69a1",
      "sizeBytes": 21028
    },
    {
      "group": "root",
      "relativePath": "governance/emission-contracts/pbpk-qualification-summary-emission.v1.schema.json",
      "sha256": "887a51d19fe908beb0f759fae75d4a327859e9516c0a52de121743c6d1ff662b",
      "sizeBytes": 5144
    },
    {
      "group": "root",
      "relativePath": "governance/fixtures/pbpk-qualification-summary.pristine.json",
      "sha256": "265b82138876e174d159ea78a665fa6d73f80ea5baf92ee78ec42cc4059234e0",
      "sizeBytes": 7530
    },
    {
      "group": "root",
      "relativePath": "reference_models/reference_compound_population_rxode2_model.R",
      "sha256": "89b6c44e75ebf77f66906e910c2118bfa33475b7b8b0a03ca43c6f3d9c773e22",
      "sizeBytes": 58551
    },
    {
      "group": "contract",
      "relativePath": "schemas/README.md",
      "sha256": "2f58bea343ec1a49d9c25dbaadc3d36bfa87cebb483f280e776034d0927f4339",
      "sizeBytes": 1143
    },
    {
      "group": "contract",
      "relativePath": "schemas/assessmentContext.v1.json",
      "sha256": "2849beb31892bce04753f732e5bf538595a2a060b9c2c25d291f317640eda20c",
      "sizeBytes": 5466
    },
    {
      "group": "contract",
      "relativePath": "schemas/berInputBundle.v1.json",
      "sha256": "33ef182c56a8fe62d0714eab202936bde85c2712c6c8fe2d978da8594c31a630",
      "sizeBytes": 6424
    },
    {
      "group": "contract",
      "relativePath": "schemas/internalExposureEstimate.v1.json",
      "sha256": "c10faa3b5102efe7469dd45a93127dcfb16790cf01d1804e1af10e289b6e9880",
      "sizeBytes": 6073
    },
    {
      "group": "contract",
      "relativePath": "schemas/pbpkQualificationSummary.v1.json",
      "sha256": "20eb7f265c12d406d453614e8c3a704d19fb8ae6527390d9a9ed6f401cdec2d3",
      "sizeBytes": 10701
    },
    {
      "group": "contract",
      "relativePath": "schemas/pointOfDepartureReference.v1.json",
      "sha256": "daffc84aea8e2b1103f54144490670ac5083ae6b69bc447328ec6b72b86ba14d",
      "sizeBytes": 4218
    },
    {
      "group": "contract",
      "relativePath": "schemas/uncertaintyHandoff.v1.json",
      "sha256": "4547fbcd1014e439abbf5f98ce1e19e0320be8e81eb30102d6a0099fce32d86e",
      "sizeBytes": 2955
    },
    {
      "group": "contract",
      "relativePath": "schemas/uncertaintyRegisterReference.v1.json",
      "sha256": "38808ece8fa55cc3b233f5b3966d480616983d953d0f8f7290cb6191e7222bb6",
      "sizeBytes": 2655
    },
    {
      "group": "contract",
      "relativePath": "schemas/uncertaintySummary.v1.json",
      "sha256": "ea1f95e8bd2786468c0a946f0c2dbbba0045411024292affb052efd33c9e00c3",
      "sizeBytes": 4735
    },
    {
      "group": "contract",
      "relativePath": "schemas/examples/assessmentContext.v1.example.json",
      "sha256": "774828884b6705892187768b505b1c3f5e36ebe83d2a2f570847145297bf3d0c",
      "sizeBytes": 2771
    },
    {
      "group": "contract",
      "relativePath": "schemas/examples/berInputBundle.v1.example.json",
      "sha256": "9a8e3c7899007dc4181ce002b0be8717ad7c21adb8c8f489e3d1245a16efd163",
      "sizeBytes": 2017
    },
    {
      "group": "contract",
      "relativePath": "schemas/examples/internalExposureEstimate.v1.example.json",
      "sha256": "0c036bb9fcbd90dd8ad48850f907b6edb4c228d15fa69ccbd65e21557ff1fab8",
      "sizeBytes": 1540
    },
    {
      "group": "contract",
      "relativePath": "schemas/examples/pbpkQualificationSummary.v1.example.json",
      "sha256": "66bd8b255e52c125e72b18eaf36ea49ed95d0af5c6f4a050d483b5bb0e3697eb",
      "sizeBytes": 6962
    },
    {
      "group": "contract",
      "relativePath": "schemas/examples/pointOfDepartureReference.v1.example.json",
      "sha256": "9fc6d1c842bb3e26da85b7748a0359b247d8f322f840ce15b091efc965cacf00",
      "sizeBytes": 1352
    },
    {
      "group": "contract",
      "relativePath": "schemas/examples/uncertaintyHandoff.v1.example.json",
      "sha256": "ef372636efb1a13dd26151618eaf440bbde90fad5e600b0ab13945187fb0a03c",
      "sizeBytes": 1682
    },
    {
      "group": "contract",
      "relativePath": "schemas/examples/uncertaintyRegisterReference.v1.example.json",
      "sha256": "652fd3674c30263e5da3e299418327ec4d06811f75f661deff63b2d152b1841f",
      "sizeBytes": 829
    },
    {
      "group": "contract",
      "relativePath": "schemas/examples/uncertaintySummary.v1.example.json",
      "sha256": "9cb008aadd06a2fb4f12dae6ea46023e6f30f30011d851ad76ad9f0f2c9bd181",
      "sizeBytes": 2021
    },
    {
      "group": "operations",
      "relativePath": "scripts/backfill_review_signoff_index.py",
      "sha256": "c3f20a0199db28dc8ac7384774ef6be7a2df9becc586e2a02ad9f0b08f9c802e",
      "sizeBytes": 2879
    },
    {
      "group": "operations",
      "relativePath": "scripts/build_cimetidine_cross_system_demo.py",
      "sha256": "3d837b3905526ed252020120e3ae0d8d03ec6005f20461ea944a4a4d85d96a9f",
      "sizeBytes": 27768
    },
    {
      "group": "operations",
      "relativePath": "scripts/build_rxode2_worker_image.sh",
      "sha256": "5174a4bc04a96f68cbcfdf6e45729f987875eb3df0d918cebeb8d366284cad2f",
      "sizeBytes": 702
    },
    {
      "group": "operations",
      "relativePath": "scripts/build_spine_projection_goldens.py",
      "sha256": "9683c80d375428ca60e2c04662d00dcada2512f8bad483079ee4321905eef428",
      "sizeBytes": 3531
    },
    {
      "group": "operations",
      "relativePath": "scripts/check_distribution_artifacts.py",
      "sha256": "12934c81c14241f6fb28705c97e9eb443e29c75b5c71005cc0dbb394c57f6084",
      "sizeBytes": 12404
    },
    {
      "group": "operations",
      "relativePath": "scripts/check_installed_package_contract.py",
      "sha256": "e63b48f3f0b7d0f5093f31f157e1b656c62a207b23021f3dd127801094a177ea",
      "sizeBytes": 7169
    },
    {
      "group": "operations",
      "relativePath": "scripts/check_release_metadata.py",
      "sha256": "971bf6472a31e184ac1e55fc17886a69154dd83ac9adb7e1cfef0579ebaf896b",
      "sizeBytes": 5670
    },
    {
      "group": "operations",
      "relativePath": "scripts/check_runtime_contract_env.py",
      "sha256": "82cbd13b4c7c4fef29b06cac4d9552f7db236985c1e7c348391e7f929b35d9a0",
      "sizeBytes": 1515
    },
    {
      "group": "operations",
      "relativePath": "scripts/contract_stage_utils.py",
      "sha256": "52eb69faebf428a15bd0fb03c665fecbb76aa6913cc99bbce53609756dabc455",
      "sizeBytes": 1342
    },
    {
      "group": "operations",
      "relativePath": "scripts/deploy_hardened_stack.sh",
      "sha256": "a40c597ddb4d6c64f6f6cd5e17e7d03620843d8ba37431ff9681fbbed005c90f",
      "sizeBytes": 678
    },
    {
      "group": "operations",
      "relativePath": "scripts/deploy_rxode2_stack.sh",
      "sha256": "d49c78b7cbfc89bdab8f685f33d027baa076b5a9434035b5528578e92c76fb0e",
      "sizeBytes": 492
    },
    {
      "group": "operations",
      "relativePath": "scripts/deploy_s3_audit_smoke_stack.sh",
      "sha256": "e2097f1c9eb6adafd0a2d3836f22ad75aa3abef4a05e7ec5abbabbd64cb5aa55",
      "sizeBytes": 1680
    },
    {
      "group": "operations",
      "relativePath": "scripts/deploy_source_overlay_stack.sh",
      "sha256": "716e70f6b7aba72d2e8af0e582c70b0071dee58985ccd3a00f3a188b999b92cf",
      "sizeBytes": 583
    },
    {
      "group": "operations",
      "relativePath": "scripts/esqlabs_models.py",
      "sha256": "1ded7cfbc814a2879f62930f3c143c03e41d6a680b690d0f26e870c60b3f2557",
      "sizeBytes": 24518
    },
    {
      "group": "operations",
      "relativePath": "scripts/export_api_docs.py",
      "sha256": "e54c3ddc5ee0307728ae4bc35a035d3430c446b7eb5916dc57e22f4f15377374",
      "sizeBytes": 13940
    },
    {
      "group": "operations",
      "relativePath": "scripts/fetch_regulatory_goldset.py",
      "sha256": "fc76b285b99b7308c617bd7e3444ab2676d580fccc708b5104b7dda7b0aec5fd",
      "sizeBytes": 8909
    },
    {
      "group": "operations",
      "relativePath": "scripts/generate_cisplatin_progress_figures.py",
      "sha256": "373b8d86fd7d665b648f73b7c2be1d94f2c1b60089b73c597a2867bcfc32942b",
      "sizeBytes": 12585
    },
    {
      "group": "operations",
      "relativePath": "scripts/generate_contract_artifacts.py",
      "sha256": "85b0d19cda74b3bce4cbc3cc0f9690ade47ae6e3233245d72cf9af51120b7a76",
      "sizeBytes": 16779
    },
    {
      "group": "operations",
      "relativePath": "scripts/generate_reference_model_live_audit_pdf.py",
      "sha256": "3bc6523bd0a34146cc672141f6126478f3f0bf3d254c230aef3b95cf1734c762",
      "sizeBytes": 44710
    },
    {
      "group": "operations",
      "relativePath": "scripts/generate_regulatory_goldset_audit.py",
      "sha256": "ef244652dad5862ad46c25e1dd6b844a148389dcf7697c242577b3b268e6a0e2",
      "sizeBytes": 9701
    },
    {
      "group": "operations",
      "relativePath": "scripts/generate_repo_concat.py",
      "sha256": "3d79fc32d44a44377aa4e02abe7b430ff1015663e226199a1a8788fa9d86a40c",
      "sizeBytes": 3921
    },
    {
      "group": "operations",
      "relativePath": "scripts/ospsuite_bridge.R",
      "sha256": "e9d121279d3042e90bd259ae7b218cc7234fa3a2db6355f1bd238cf60b00ff5c",
      "sizeBytes": 341953
    },
    {
      "group": "operations",
      "relativePath": "scripts/population_load_test.py",
      "sha256": "0e5a9584ef2c4f1b19dc4e6f1f75d258a2ab1d32e9dcd7165e2ea770f94999e0",
      "sizeBytes": 13973
    },
    {
      "group": "operations",
      "relativePath": "scripts/public_release_preflight.py",
      "sha256": "260a1f5ff7abeb7574342bd65cca55e890092a47e344fda0d02a648e1ae008ca",
      "sizeBytes": 13633
    },
    {
      "group": "operations",
      "relativePath": "scripts/refresh_rxode2_worker_image.sh",
      "sha256": "9477aefe375d3b2e35e7cc12550a957ac0fc8a4d4cca9fbce3f34be92ee8bcb9",
      "sizeBytes": 558
    },
    {
      "group": "operations",
      "relativePath": "scripts/release_readiness_check.py",
      "sha256": "f35f5b7fcb4425063b44d4070cb58d4a225b4f0538b5df2546e65690afdbe4ea",
      "sizeBytes": 71615
    },
    {
      "group": "operations",
      "relativePath": "scripts/render_cimetidine_case_study_figures.py",
      "sha256": "f2a07162ee682206a6b7f457846621f5397ea3558223c44f17086d81529c11e6",
      "sizeBytes": 15113
    },
    {
      "group": "operations",
      "relativePath": "scripts/runtime_src_overlay.pth",
      "sha256": "716b898bb8a6ff3a5b1661741d9d174363dc9ace877544bee0f18d9882965ab7",
      "sizeBytes": 240
    },
    {
      "group": "operations",
      "relativePath": "scripts/s3_audit_smoke.py",
      "sha256": "a9b991da6eddc205b40d151b24b6a9fceafed03c1a9b61cbdaf6b1acfad1725e",
      "sizeBytes": 8061
    },
    {
      "group": "operations",
      "relativePath": "scripts/scientific_invariants_gate.py",
      "sha256": "6177608ef9deb19b80bed5dd93cb2f0e38a22e0da02419d10ed8ccfd5b73dded",
      "sizeBytes": 9675
    },
    {
      "group": "operations",
      "relativePath": "scripts/validate_model_manifests.py",
      "sha256": "773d26392adcae0e748a3f5c3738e61ec7798eb6a0a8da779f9535f8985f6001",
      "sizeBytes": 7954
    },
    {
      "group": "operations",
      "relativePath": "scripts/vendor_verify.py",
      "sha256": "fd53730405631b193aaf2e927b4aa32039ff84b749c15e451bb07fb18774240f",
      "sizeBytes": 5185
    },
    {
      "group": "operations",
      "relativePath": "scripts/wait_for_runtime_ready.py",
      "sha256": "fa18ce884ba790f7d208fde156709b2735e4678e68dc75461a4cbe04569364be",
      "sizeBytes": 5658
    },
    {
      "group": "operations",
      "relativePath": "scripts/workspace_model_smoke.py",
      "sha256": "c9f201b0958028473a5434a8704130492021f7fffc8cb42e28b3b9d357257684",
      "sizeBytes": 13656
    },
    {
      "group": "root",
      "relativePath": "sdk2/.dockerignore",
      "sha256": "45d714141fcac73b5053fb0a990efbd2d3af986e3688518e5fdbe638202fe396",
      "sizeBytes": 57
    },
    {
      "group": "root",
      "relativePath": "sdk2/.gitignore",
      "sha256": "43e2ba607ccdefcb647872d8a79546a7cba8d7960231d692311b4700b4e40e21",
      "sizeBytes": 53
    },
    {
      "group": "root",
      "relativePath": "sdk2/Dockerfile",
      "sha256": "1493d5d3287238deba72822abef87a070d7ed48c55d079b13586829e4f968f23",
      "sizeBytes": 408
    },
    {
      "group": "root",
      "relativePath": "sdk2/README.md",
      "sha256": "1b513ae86d711c0a9eaefaee23677c00b30bc24469f6acb13c807b1f3b3df481",
      "sizeBytes": 3891
    },
    {
      "group": "root",
      "relativePath": "sdk2/pyproject.toml",
      "sha256": "f6fee6041cc707f4c2b37aa623eb8f3d035bbf398081ba6ad55e17bd0c10fdf9",
      "sizeBytes": 875
    },
    {
      "group": "root",
      "relativePath": "sdk2/uv.lock",
      "sha256": "6d725c7aae937255a30651ea3a70b884757a14a8a9a5e9ef442a4cb42be426b1",
      "sizeBytes": 167857
    },
    {
      "group": "root",
      "relativePath": "sdk2/scripts/audit_locks.py",
      "sha256": "e2b33e998a3ef22c4bd14d20de6d95242c0e637af2ffa4cba1546a1eb8e15eb9",
      "sizeBytes": 1424
    },
    {
      "group": "root",
      "relativePath": "sdk2/scripts/backend_fixture.py",
      "sha256": "5ef1466f06385a654be406a948a565582c5556dbc283ef518cffb165d05d9cc4",
      "sizeBytes": 1320
    },
    {
      "group": "root",
      "relativePath": "sdk2/scripts/protocol_probe.py",
      "sha256": "8864ac353964678575c54b71a58b94989ee2ffdbfe1ec19b33fe66488f1f3abb",
      "sizeBytes": 10413
    },
    {
      "group": "root",
      "relativePath": "sdk2/scripts/stdio_launcher.py",
      "sha256": "586e2ded43ee1c5e2fdc089552f9e29f85634844a98a1715b6396c769fa24c51",
      "sizeBytes": 136
    },
    {
      "group": "root",
      "relativePath": "sdk2/scripts/verify_protocol_clients.py",
      "sha256": "cd9dbe246989203e6eed67fc3f75a7235f068f33934aae397054ccdc46c438f8",
      "sizeBytes": 12005
    },
    {
      "group": "root",
      "relativePath": "sdk2/src/pbpk_mcp_sdk2/__init__.py",
      "sha256": "98999ddd8b1800cad004f8ff601b30f9f54babbeb007881e58b6061d667fb4fc",
      "sizeBytes": 108
    },
    {
      "group": "root",
      "relativePath": "sdk2/src/pbpk_mcp_sdk2/backend.py",
      "sha256": "ea17c22bffcf897953dce16a705067c4e96cec50f5d849fcdbabd141a5d5f34d",
      "sizeBytes": 5219
    },
    {
      "group": "root",
      "relativePath": "sdk2/src/pbpk_mcp_sdk2/body_limit.py",
      "sha256": "607478f699694b3ae5ddd0c4a60f4529da1eea06fee66996762dd21f70d79ed0",
      "sizeBytes": 2423
    },
    {
      "group": "root",
      "relativePath": "sdk2/src/pbpk_mcp_sdk2/http.py",
      "sha256": "27dc65c54d8c500e4d9b8d356a16e07bfdbf9a14e4370261cf6a5b96cb304a5d",
      "sizeBytes": 7682
    },
    {
      "group": "root",
      "relativePath": "sdk2/src/pbpk_mcp_sdk2/main.py",
      "sha256": "e0453a44a5c6ccefda27e912485de98528bb4ff20a4c9dd39882dea36020b17b",
      "sizeBytes": 952
    },
    {
      "group": "root",
      "relativePath": "sdk2/src/pbpk_mcp_sdk2/server.py",
      "sha256": "b332fc64e2f3aae465dee6c0f896a421b9c08c72ba40759b3828b6104aa959ae",
      "sizeBytes": 4687
    },
    {
      "group": "root",
      "relativePath": "sdk2/src/pbpk_mcp_sdk2/settings.py",
      "sha256": "1d039c7d4c955a9d7326c79a5234ddae710de61339f580a4f99b562725b7f140",
      "sizeBytes": 1960
    },
    {
      "group": "root",
      "relativePath": "sdk2/tests/test_browser.py",
      "sha256": "78bcb144f930fd7b186c2473d231b809a5ec645ddc7ed604e4ce90f951e9e5ee",
      "sizeBytes": 2922
    },
    {
      "group": "root",
      "relativePath": "sdk2/tests/test_single_use_auth.py",
      "sha256": "97b8cf92f0bfd277049fe44cb38433f5ff807eb8075cf2da7627ae4ca021cde0",
      "sizeBytes": 3530
    },
    {
      "group": "root",
      "relativePath": "sdk2/tests/test_transport.py",
      "sha256": "ff22b3eaa972b7b20aebb56fc63b346c8fcfac57bc9c8c1df88561dd0471779a",
      "sizeBytes": 9279
    },
    {
      "group": "root",
      "relativePath": "sdk2/tests/compatibility/legacy-client/pyproject.toml",
      "sha256": "0d8fa796ac9fe6660fd646b197e60b4a62b291f22d96bb54cbd4aaa8b41ca3b1",
      "sizeBytes": 259
    },
    {
      "group": "root",
      "relativePath": "sdk2/tests/compatibility/legacy-client/uv.lock",
      "sha256": "bf95a34d6ef732c37d70d8b133dfc1807c504981cdafccab18e6bb657421cdb0",
      "sizeBytes": 189512
    },
    {
      "group": "source",
      "relativePath": "src/mcp/__init__.py",
      "sha256": "26cbbf0aa16fa900b6439ec88005b76f78e57543f4e9aa34219b3490a47f478c",
      "sizeBytes": 907
    },
    {
      "group": "source",
      "relativePath": "src/mcp/session_registry.py",
      "sha256": "5f9584253786310aeec2b7b6f7aa0b49851b59710a297dae000d9c99013d983a",
      "sizeBytes": 347
    },
    {
      "group": "source",
      "relativePath": "src/mcp/tools/__init__.py",
      "sha256": "70c2744bee2aedb99e42ffe7ef46c59a1a92e56a746baf02244fd78bbbb11ca2",
      "sizeBytes": 352
    },
    {
      "group": "source",
      "relativePath": "src/mcp/tools/calculate_pk_parameters.py",
      "sha256": "de19e9c52131bf2db938c09c66200ac5b4fb11c94b1246d87ac43ec980195bc4",
      "sizeBytes": 400
    },
    {
      "group": "source",
      "relativePath": "src/mcp/tools/cancel_job.py",
      "sha256": "2e50bb008895348e0a03adb511345e130e976fb406045d927be8c84fa305a14d",
      "sizeBytes": 348
    },
    {
      "group": "source",
      "relativePath": "src/mcp/tools/discover_models.py",
      "sha256": "0cea42bd9369f9aca20601fd0ac8099f069ac5b62c999bf23c84f51ecc2f6516",
      "sizeBytes": 368
    },
    {
      "group": "source",
      "relativePath": "src/mcp/tools/export_oecd_report.py",
      "sha256": "38cf269c8b5b579d899a6da1c172379fd4f31b578c89d5317309cffadd1aaf87",
      "sizeBytes": 380
    },
    {
      "group": "source",
      "relativePath": "src/mcp/tools/get_job_status.py",
      "sha256": "c5035828e7be5318fb80a4b5e47b498ea023d2431cfea64e02df38439a7007c0",
      "sizeBytes": 364
    },
    {
      "group": "source",
      "relativePath": "src/mcp/tools/get_parameter_value.py",
      "sha256": "1bcedadb4a5037a9d97d9722aa9ac4fd74fa467f74151fc22e9d553aea76f152",
      "sizeBytes": 384
    },
    {
      "group": "source",
      "relativePath": "src/mcp/tools/get_population_results.py",
      "sha256": "5bb4aefa2f6f5151abf0ea884ec65e5be82d293fb5b3bf546dd14e787803b92f",
      "sizeBytes": 396
    },
    {
      "group": "source",
      "relativePath": "src/mcp/tools/get_results.py",
      "sha256": "e980b569df8ff604f48fce6f9730aed99b201e7bf01dc0746a37e96128a88ed2",
      "sizeBytes": 352
    },
    {
      "group": "source",
      "relativePath": "src/mcp/tools/ingest_external_pbpk_bundle.py",
      "sha256": "70eb43597c2f739919e0b9f8bf78a7a04d95d8d19d59591f6559a896cae9583a",
      "sizeBytes": 416
    },
    {
      "group": "source",
      "relativePath": "src/mcp/tools/list_parameters.py",
      "sha256": "56a8c53608ad7b7ede5de95a71fc55def6cab9de3b5d0299618ef4764f18aa60",
      "sizeBytes": 368
    },
    {
      "group": "source",
      "relativePath": "src/mcp/tools/load_simulation.py",
      "sha256": "92d024fbb35eddc31e22a0062b361e1b70f87d875289c61dda789e16d3b22cd5",
      "sizeBytes": 368
    },
    {
      "group": "source",
      "relativePath": "src/mcp/tools/run_parameter_consistency_check.py",
      "sha256": "8fc64dcc44dc219570f0de85b57413de03cdbb8253911af593480bf2f2725598",
      "sizeBytes": 432
    },
    {
      "group": "source",
      "relativePath": "src/mcp/tools/run_population_simulation.py",
      "sha256": "995a35d6d6be1e9f11f9ad3e5b6994805b5aa41ab9c6844b8afb6360d1bbb6f0",
      "sizeBytes": 408
    },
    {
      "group": "source",
      "relativePath": "src/mcp/tools/run_sensitivity_analysis.py",
      "sha256": "b85aaaa0e2d39b214f33f4eaf9569786e150324c5527c409ace02245faa7c040",
      "sizeBytes": 404
    },
    {
      "group": "source",
      "relativePath": "src/mcp/tools/run_simulation.py",
      "sha256": "9654b36141baf1c9e36c31f56a098099a62f23c1b6504cb4e3f2d3f4e08fc1ae",
      "sizeBytes": 364
    },
    {
      "group": "source",
      "relativePath": "src/mcp/tools/run_verification_checks.py",
      "sha256": "ceb613b545510d4cd3ff7d8221bfcbe02197371309569ca08f073eb991ab3112",
      "sizeBytes": 400
    },
    {
      "group": "source",
      "relativePath": "src/mcp/tools/set_parameter_value.py",
      "sha256": "96eb25abe4d265e46a0094cb08d2e6eadbd429ea8b10646522605977a69ba5c6",
      "sizeBytes": 384
    },
    {
      "group": "source",
      "relativePath": "src/mcp/tools/validate_model_manifest.py",
      "sha256": "d37d0ba6fda3e1673e65adfd9a26f7be2bfc5d7c3e04f672ebf865836c91b8a8",
      "sizeBytes": 400
    },
    {
      "group": "source",
      "relativePath": "src/mcp/tools/validate_simulation_request.py",
      "sha256": "81c0536ed07e068257b4323984d4c5f0b5c775d585eb3368e62abb513f1752c7",
      "sizeBytes": 416
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/__init__.py",
      "sha256": "e4b24368fbc4a8b6b4c3218d94e72aa3be63e5d24929dd37dca937e8e83cde96",
      "sizeBytes": 311
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/app.py",
      "sha256": "5f1cd6f7291be8cd4cd38a7b0a2180bb4308571b4a169d739c97ac8b8f92cb0e",
      "sizeBytes": 16073
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/config.py",
      "sha256": "a60d43d9992d371a03f73024bd51f016ac682a2da8bc6fac0e4bcaf892538378",
      "sizeBytes": 25387
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/constants.py",
      "sha256": "cbc357731d7dc67082c32f79d91d0a253cc3fc47ff41fb86dc0a9ffde838bdd6",
      "sizeBytes": 158
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/curated_publication.py",
      "sha256": "f85bff414c511b19ed7284db4c07fc11be00344af0d0202444d7b5c3374004be",
      "sizeBytes": 839
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/dependencies.py",
      "sha256": "1f104cbc42697c56b70a388b0349ded68fce663bcd099f700760b8546c6feb8f",
      "sizeBytes": 1744
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/errors.py",
      "sha256": "8a8a661e3b82c9688414622a8e46e073275a710cb78f1b99572da2fe1010bc0e",
      "sizeBytes": 7816
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/logging.py",
      "sha256": "d3da2da31d7d5a97cc22ca53e4c505a4f308b2ccb6729e9e89e0d1b4f6358208",
      "sizeBytes": 1490
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/main.py",
      "sha256": "f8dbbc8f378d29755fd8309b5adaf966a48b93277036451f9379dac881490edd",
      "sizeBytes": 499
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/model_catalog.py",
      "sha256": "d157cb6af53aa0da7d897c4eed4c0aa53c3bdd7384742fd5e148098d8a23fba1",
      "sizeBytes": 12553
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/model_manifest.py",
      "sha256": "e2d1b9732edc940a21021341ee99f6f9e9fbd7e02862eb58a7bb3e389e6adfdc",
      "sizeBytes": 89457
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/parameter_bounds.py",
      "sha256": "95286e26d40374f1f73963817b64a3b0ce9c0b9a4152fdfd8ea63e464f8ea7ef",
      "sizeBytes": 18753
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/review_signoff.py",
      "sha256": "1dfa1c929987354fb7f1fa0f9805041c87eb59c89a07688d75580e8090bc00df",
      "sizeBytes": 19152
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/reviewer_advisory.py",
      "sha256": "c0a119009872cb448595b502bc65ceacce852f5cc925773ee64627550777f942",
      "sizeBytes": 4065
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/session_registry.py",
      "sha256": "3a893ea7ccc06ac68c22b816cf699847ae536414910ea96474d40d42b9a62d9a",
      "sizeBytes": 10862
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/trust_surface.py",
      "sha256": "4f969e87ef43bc504d51e41b83d1ae0ab536f26d2402e20f6c0484fc86773f21",
      "sizeBytes": 14316
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/adapter/__init__.py",
      "sha256": "50e2c0841f419c57390b1628eb49ab209db08740aac3b609de2302cafbe7fbf6",
      "sizeBytes": 331
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/adapter/environment.py",
      "sha256": "4483a37cfbf991800b33cc38e538f8f9ec7dc80ece9e208e05a350756252ec04",
      "sizeBytes": 3254
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/adapter/errors.py",
      "sha256": "3a17fd6b38082aad8f59bba11dedd1a374a7c3e846e42c03a1c7b8f091fb67ff",
      "sizeBytes": 776
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/adapter/interface.py",
      "sha256": "51ac8394124b55880339db9b0a028ff7599c34c61ab05a0ca47077e1e3a40e93",
      "sizeBytes": 4977
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/adapter/mock.py",
      "sha256": "788ac05af8d37d6c1368d09cc2ab079ab4e0333c6d7bc0ed700ca6dc3249b91c",
      "sizeBytes": 12656
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/adapter/ospsuite.py",
      "sha256": "3778e7bba63b0b2cb723bfca19c666581c30c6d9c31704bf1d7708a7711cba84",
      "sizeBytes": 27156
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/adapter/schema.py",
      "sha256": "ccb81a3f8cf72fa0b925c9c190df6a7ca94023e1efa89b6a0eaace7d598cb0d4",
      "sizeBytes": 3089
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/agent/__init__.py",
      "sha256": "876f3a768c80a05466b89ffb12a170926adecc44e6a00d054c1c83cf60971ac5",
      "sizeBytes": 1851
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/agent/langchain_scaffolding.py",
      "sha256": "928d11b088435b2484c9ca055f78b30ef6a5892ccf4859671d7a66d70057f666",
      "sizeBytes": 40260
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/agent/prompts.py",
      "sha256": "4042448017bad80c6773b1c179ea423c38327acb263ab194ea38e5e1a2aad2a4",
      "sizeBytes": 6782
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/agent/sensitivity.py",
      "sha256": "b98cef24d3d6a402398f743769f40d721aa6d3ba61f79ec365d16f4539f1eb28",
      "sizeBytes": 18081
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/audit/__init__.py",
      "sha256": "e93692eba387e51189188a132154d48a949d388b6e97a4a9776cb6c3abf03bd4",
      "sizeBytes": 491
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/audit/jobs.py",
      "sha256": "69723be390695e122a303782afc861f3499c8803f7902a16c0bb8f68f1c89a87",
      "sizeBytes": 2475
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/audit/middleware.py",
      "sha256": "d72e96b5cb0065118c799ef04574bccaed4215e657780bef1d437fe2e693ccac",
      "sizeBytes": 3938
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/audit/sweep_detection.py",
      "sha256": "f9473a169f0f67407ebf1a05a82a4e6a62722b17d2f07f7cc9bcfe8ec90b1887",
      "sizeBytes": 3474
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/audit/sweep_review.py",
      "sha256": "2f2a2a89d50714e8de189a996bdf28e7a17e4567a4c4dfb31eb2b6dfd9bd6eaa",
      "sizeBytes": 5776
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/audit/trail.py",
      "sha256": "fb477a6d1a4fab28b34738868c60751749ff21574427a43477a2b84245daaeb1",
      "sizeBytes": 34151
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/audit/verify.py",
      "sha256": "578251fd9051960a7f188cca35a021a22e766503ba861e4362a0ae20e808bb97",
      "sizeBytes": 13070
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/benchmarking/__init__.py",
      "sha256": "62fb79a3b8b4eabf773ea302301011084c74fc08dea65cd77904639c407c0c9b",
      "sizeBytes": 201
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/benchmarking/__main__.py",
      "sha256": "c51470c373ced0958343482c6adfb1ae30841974138d31374d21b1f35d6af8df",
      "sizeBytes": 172
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/benchmarking/cli.py",
      "sha256": "671fbc2b6a58d6d95b1b097199d01b22f96d27eee74f05e4fafd1e7dcefb53a5",
      "sizeBytes": 31802
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/benchmarking/regulatory_goldset.py",
      "sha256": "6760efa0d01df3e79250c095d6d07d59e2bff3dd3868f8f0740728dc1eaa6420",
      "sizeBytes": 53551
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/contract/__init__.py",
      "sha256": "4243ff28761358c0d031c13e9246f368c23198fc6ed1ba6289419838182fba31",
      "sizeBytes": 537
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/contract/publication_inventory.py",
      "sha256": "60339a923f15b3f51888c7a756b0ba117c05421980d15e212c8b63ce48e5f189",
      "sizeBytes": 863
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/literature/actions.py",
      "sha256": "857b82b61127013c3479566aec2a980c76847aba3c4115ac66b259c2a103ac68",
      "sizeBytes": 5502
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/literature/evaluation.py",
      "sha256": "8064e40f7d175b3c473468a99365ffc437585d3d2045b2415b51e5dc0766914b",
      "sizeBytes": 4196
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/literature/extractors.py",
      "sha256": "17e9af7f0fb75d1b63e5a40cf1c4e5dd61063e28f32afdcfd42aa3a900a8e193",
      "sizeBytes": 6374
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/literature/interfaces.py",
      "sha256": "9ffc28959709f4cf590109030d079e1c1f9aef5971ed610b2c0911a19294ab3f",
      "sizeBytes": 1251
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/literature/models.py",
      "sha256": "84755d705ee8f812d83324db6b9535379399eafd2a4b3afceb06c681b110813a",
      "sizeBytes": 1901
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/literature/pipeline.py",
      "sha256": "4437d6e4b3b711063a67dc2a74ed55d2ec8c6b812d9fad3c65a10159a1049fea",
      "sizeBytes": 2853
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/literature/validation.py",
      "sha256": "c0c939db7105c3db5310d80681a1f7387e9d57aff4257239abd7c6b90ba838b2",
      "sizeBytes": 2508
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/parity/__init__.py",
      "sha256": "4b07a414f60d8e610785f644a4a018e43f8d32ab6fe71442a6f4188280d47f54",
      "sizeBytes": 166
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/parity/data.py",
      "sha256": "12e5b74bc66b26fa941dc58d27edeaba5152170828fe654f599882cf9570ca42",
      "sizeBytes": 5908
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/parity/suite.py",
      "sha256": "69e96e551ca00b3411bfc9815d13c65520208456b0b3f638a11a81af171113e3",
      "sizeBytes": 11910
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/pbpk_tools/__init__.py",
      "sha256": "e25e7ddda22678040943a9d6b70846044da9346df7e9d54760881a9b92e95612",
      "sizeBytes": 4228
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/pbpk_tools/calculate_pk_parameters.py",
      "sha256": "39132a41a0acffe9b1a130cc431ea4edeee757250479ddfbb4a752ee671f8d80",
      "sizeBytes": 14230
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/pbpk_tools/cancel_job.py",
      "sha256": "4c2ab92e5be22018a1749fc4dfd9ecd3ad08cd1d3968a0249dbc6fe1a5626eeb",
      "sizeBytes": 1449
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/pbpk_tools/discover_models.py",
      "sha256": "69a02278cf6d0af5bb220a9aff9f623a3cb06cf4ee802eae49370ad2d460ce5f",
      "sizeBytes": 3843
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/pbpk_tools/export_oecd_report.py",
      "sha256": "99a54e052055f9c346e98058b00adfe724e4857e76fb149415a932d06656089d",
      "sizeBytes": 3969
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/pbpk_tools/get_job_status.py",
      "sha256": "7fe92f3a91290eebf52b8dcc6d4e5eb8a6a005cfd848b8e73729d21d1222a1b9",
      "sizeBytes": 4735
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/pbpk_tools/get_parameter_value.py",
      "sha256": "21e8932547258edca504b61793ff40449563c257955573efecacc29d4c4aeaee",
      "sizeBytes": 2365
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/pbpk_tools/get_population_results.py",
      "sha256": "4575abe1dd23eb3b16f57cd7cf025f6c22a3f8165d8468a2f496916eb8bc0b73",
      "sizeBytes": 2164
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/pbpk_tools/get_results.py",
      "sha256": "527a367817f9db29a20b8445fa4dbf801ea3ea2cbab0b2a7cf4077949190e0f0",
      "sizeBytes": 2779
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/pbpk_tools/ingest_external_pbpk_bundle.py",
      "sha256": "ad7c86435bedeb6da908602cb17dd7c6ee38f852ec3fb3545053c94f4ad2e175",
      "sizeBytes": 90390
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/pbpk_tools/list_parameters.py",
      "sha256": "d68228633801c65c5aa84cc217a323131e139cd513702ee9c1857d18fce2b5e6",
      "sizeBytes": 2284
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/pbpk_tools/load_simulation.py",
      "sha256": "f428a9f666873071df351ea97f93e6166a5e59b67b505c5f03428e316717b1f3",
      "sizeBytes": 8993
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/pbpk_tools/run_parameter_consistency_check.py",
      "sha256": "e1e2b888b0ed18817a4814bcda42e95f6936db8f555574fa213b735ff2ca7d70",
      "sizeBytes": 1913
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/pbpk_tools/run_population_simulation.py",
      "sha256": "a0375a22260a54e1d4613ac0781c5854d18bb34ef86570a62761e031977c235e",
      "sizeBytes": 7088
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/pbpk_tools/run_sensitivity_analysis.py",
      "sha256": "d455f54af62ee0583e2c2602006d9fd3c8653bd5c99c812f643775a4a3baa8d9",
      "sizeBytes": 10744
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/pbpk_tools/run_simulation.py",
      "sha256": "5f8b8ecd15bdaf01806a6c82d8ef76806a8ff42d4b0830e2772c3033ddc991d4",
      "sizeBytes": 2924
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/pbpk_tools/run_verification_checks.py",
      "sha256": "13848581a4d2b148fdb32e4a99244e8b9b46eaa56423d76af93eac58e88f540c",
      "sizeBytes": 6042
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/pbpk_tools/set_parameter_value.py",
      "sha256": "af2a9e0dba3d8202a3a29d233122d4554a9f5c3a7648ad12cfd622c4aaf9edc3",
      "sizeBytes": 9874
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/pbpk_tools/validate_model_manifest.py",
      "sha256": "7711e3542cb7e4794f331013495e62d032bf28ac20f1c786e2d3efc32ca327b9",
      "sizeBytes": 2060
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/pbpk_tools/validate_simulation_request.py",
      "sha256": "e5bf413b0528cb01d6d0612307208f7d9138f9b12053a01d554f4ec7ba39e026",
      "sizeBytes": 5303
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/routes/__init__.py",
      "sha256": "9f9c8ff32209047fe8fa2e5e620126b4cafa9a239755a258dd235e785d084bb4",
      "sizeBytes": 73
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/routes/audit.py",
      "sha256": "34cc92c2d2d8baa1c568e4817f27d805fd6187929f93a71b8f6aa1c647ec3b00",
      "sizeBytes": 3985
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/routes/jsonrpc.py",
      "sha256": "0d523e0b2ba7e97f41358416fbc4541094580b4aeeb52c5fcfb5356044c5efd5",
      "sizeBytes": 26866
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/routes/mcp.py",
      "sha256": "fdee97b6666e94b6673411294a2a3041057fb55150885c2e111600b49fe0e5e4",
      "sizeBytes": 22901
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/routes/resources.py",
      "sha256": "1777d1ad872b793cd44d1f4a04ceb434054bab2c74fc91f26d4eccd5bbf59778",
      "sizeBytes": 86
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/routes/resources_base.py",
      "sha256": "e5d354bb8cffb3d5b91f05a9e25ef3dd05a9fbd2cda4bf53624714fb1c0fd405",
      "sizeBytes": 35169
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/routes/simulation.py",
      "sha256": "95fc189396eba109afd31da6d986274d65fe6d0e36abd9ece0a490bec46ecd6e",
      "sizeBytes": 50376
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/runtime/__init__.py",
      "sha256": "7940713de76978b045ace4bff165886ca38d7009b7cc5e2f44294842e79b5894",
      "sizeBytes": 274
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/runtime/factory.py",
      "sha256": "c53349642ea527d2eaff74a0648ca3007ae900bca82b95fc34ebfbed08fc241a",
      "sizeBytes": 3179
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/runtime/session_cli.py",
      "sha256": "f21dc78f613c18fe740593264870fed2e7a6a039d6bc6d82ce9e3054d7eee333",
      "sizeBytes": 3150
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/schemas/__init__.py",
      "sha256": "d0b49334a5992a2697fc99a3b6570a2a978aa93c878f4c5a97608c5dfac513c7",
      "sizeBytes": 60
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/schemas/extraction-record.json",
      "sha256": "46f2024647b304d885a9b968bcaeded2566acc0f50e6754d856ff4422a1ba7de",
      "sizeBytes": 2655
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/security/__init__.py",
      "sha256": "abf958184fa45b6de39252fa046a65e33c29672686f3e35f3964346b4dfb7484",
      "sizeBytes": 223
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/security/auth.py",
      "sha256": "91ec95057672e95145db24b51c46391f7311d0e854704c4ffa5c34599a19b037",
      "sizeBytes": 10103
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/security/confirmation.py",
      "sha256": "ef01caa5c11b969a0520b35751e32f2638d06f4e4201beee70e04b691dc5366d",
      "sizeBytes": 1233
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/security/phi.py",
      "sha256": "8dae5ce7e85adaefaa8dbead8b3d09d995e5b847169c53d44d55b1fb2a82a7c0",
      "sizeBytes": 2599
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/security/simple_jwt.py",
      "sha256": "bd72743c9e2fb8685effbbce26c60c9d7d1822702cc03acb66929da99ef8c6f1",
      "sizeBytes": 2233
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/services/celery_app.py",
      "sha256": "fc055e703726123cede07246906f17bea78d9459b1e46eb1a918f76d3014a166",
      "sizeBytes": 3092
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/services/cross_parameter_consistency.py",
      "sha256": "0c7ab888d85ee7b302f604cdf48acab580194b2db9bb5c91bf677e1674c25886",
      "sizeBytes": 18358
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/services/job_service.py",
      "sha256": "24d0a5e2210a542867af03177a4a6d0efbacf7f627f6e0aff28ef9f2453b4897",
      "sizeBytes": 56904
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/services/llm.py",
      "sha256": "a970d62be64bc822f2b1994e624ca6f02fdd9c1a65e54dab7a1bdb2a784954d9",
      "sizeBytes": 3249
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/services/resource_quota.py",
      "sha256": "7cf1b45c5cb04620309d16de6ee92d46d45494bc8ee0ad94f57b229f35ec15b6",
      "sizeBytes": 3426
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/services/snapshot_service.py",
      "sha256": "9e93bd27131e8c14c837bdb90e171e7a1283dc0b2c3b3abb02fd499a1078984f",
      "sizeBytes": 1666
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/storage/population_store.py",
      "sha256": "3a32dd1385614609a089fc1e3d50d04cfcc08e37c558d2196e5052ff40f82e3f",
      "sizeBytes": 4743
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/storage/snapshot_store.py",
      "sha256": "b02e5b7119b57e2e01d4f3fb892863500d53817d845cceb8d54e18eae555ef3c",
      "sizeBytes": 5338
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/tools/__init__.py",
      "sha256": "5ca2ce8f6e4750df85208f6aabb1edf80a90166356782155b0cf4cdd25989fe4",
      "sizeBytes": 155
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/tools/registry.py",
      "sha256": "b8c4d0cf161e728f520acb89073a79e005ec4c2e20d489567efa05b87b67d2a1",
      "sizeBytes": 417
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/tools/registry_base.py",
      "sha256": "434779daf6a44a541238a9025a36ebda04af92b5ff1ad3de7d026a2015027939",
      "sizeBytes": 18462
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/util/__init__.py",
      "sha256": "6992a93318005c92e1c7d5f37364b233fb8b7883f516de401c454440d8354af2",
      "sizeBytes": 111
    },
    {
      "group": "source",
      "relativePath": "src/mcp_bridge/util/concurrency.py",
      "sha256": "9e5a3481efcb2e212cc6536a928c3fdc08d2209ce7a8bcb84f6c019177eeff8d",
      "sizeBytes": 481
    },
    {
      "group": "verification",
      "relativePath": "tests/test_agent_checkpoint_compatibility.py",
      "sha256": "5a3c7df44efb83506e4560ecf31edf263e2648457a3b73f8365b56c6d89865de",
      "sizeBytes": 1920
    },
    {
      "group": "verification",
      "relativePath": "tests/test_audit_trail.py",
      "sha256": "8f3c6d77a1f574157448deb2f3cc4806e43f4b9a699cca11379896d6783b1664",
      "sizeBytes": 22509
    },
    {
      "group": "verification",
      "relativePath": "tests/test_audit_verify_endpoint.py",
      "sha256": "b95d444cee4f86f9b1cf6c948ba264486d34f96e4f9af1165c824ca3af497bc1",
      "sizeBytes": 8086
    },
    {
      "group": "verification",
      "relativePath": "tests/test_backfill_review_signoff_index_script.py",
      "sha256": "a152f7c04083efbbc02627da48a4b75237fb851c1832e53cc8ba9d4ee2b3843f",
      "sizeBytes": 2508
    },
    {
      "group": "verification",
      "relativePath": "tests/test_calculate_pk_parameters.py",
      "sha256": "c069f40f636a62a75a9c0d0c67330d2dff67fda48640c2c7b3a4f4ae3d83e429",
      "sizeBytes": 5021
    },
    {
      "group": "verification",
      "relativePath": "tests/test_capability_matrix.py",
      "sha256": "307eb57a401af87e4861d24d7c9994179cf6f3541ba5f49591f11f3a25c1ae82",
      "sizeBytes": 3597
    },
    {
      "group": "verification",
      "relativePath": "tests/test_celery_runtime_contract.py",
      "sha256": "489f204090263791c7beb3201e55961aceecd986916543952741271bdc169abe",
      "sizeBytes": 697
    },
    {
      "group": "verification",
      "relativePath": "tests/test_config_contract.py",
      "sha256": "80268f2f9dfd3b1854e285007e2f55aad954387a03bea68012c91b5bda95e855",
      "sizeBytes": 3589
    },
    {
      "group": "verification",
      "relativePath": "tests/test_cross_parameter_consistency.py",
      "sha256": "aeb8c3b4b196d770ce984a36f5e6d5343115d8c015c5bb62d1e4ee05b2e44bf2",
      "sizeBytes": 6956
    },
    {
      "group": "verification",
      "relativePath": "tests/test_deployment_profiles.py",
      "sha256": "176f06047235537a81f2dc363330691f15f6ae92c4da9199424ed1257f0c3799",
      "sizeBytes": 14962
    },
    {
      "group": "verification",
      "relativePath": "tests/test_deterministic_hash.py",
      "sha256": "cccd8acc66405a21fea133500a09b182d3074af9e41811d2b4f5a283c0461bb2",
      "sizeBytes": 2021
    },
    {
      "group": "verification",
      "relativePath": "tests/test_distribution_artifacts.py",
      "sha256": "a3db829bb67d9681ed81041548d0ff78b37826f26e7f10aa9870f2bb69ddcec0",
      "sizeBytes": 10675
    },
    {
      "group": "verification",
      "relativePath": "tests/test_docs_reference_drift.py",
      "sha256": "4db7e83173d0650bb3ffff68dd8d40c836585c2ca191feb59a193838667154ed",
      "sizeBytes": 1130
    },
    {
      "group": "verification",
      "relativePath": "tests/test_esqlabs_provenance.py",
      "sha256": "7bbc3abebbefafd37e97d5d35a32832cef555745390b537755d5b90ed7a0eaa9",
      "sizeBytes": 3574
    },
    {
      "group": "verification",
      "relativePath": "tests/test_export_api_docs.py",
      "sha256": "551a24392a43ee490630ed73a78aaa87c2362454a6025c0ab692a8ea43e11d37",
      "sizeBytes": 2197
    },
    {
      "group": "verification",
      "relativePath": "tests/test_external_pbpk_bundle.py",
      "sha256": "3b65752517b987f5dc049ab3d6387e567c126fdaa8a9322d31a1865d8e42f981",
      "sizeBytes": 15964
    },
    {
      "group": "verification",
      "relativePath": "tests/test_generate_repo_concat_script.py",
      "sha256": "7921c17dfaf9ef405581f342af60d5cec8143d6defec6de0e44dd93b4666d4b7",
      "sizeBytes": 2822
    },
    {
      "group": "verification",
      "relativePath": "tests/test_github_contributor_surface.py",
      "sha256": "ee68e052bfbc6dec966674d2d01a811924f9ec52918615686925e18a42f5aa11",
      "sizeBytes": 2046
    },
    {
      "group": "verification",
      "relativePath": "tests/test_import_footprint.py",
      "sha256": "f379c28c16caf1dc97e8a9301d2c66393312aa75e91650c5fa46e93ee8c99c33",
      "sizeBytes": 1900
    },
    {
      "group": "verification",
      "relativePath": "tests/test_jwt_backend.py",
      "sha256": "6fc0a4ad01029ccfa88582691e8f66dd483f34a3c22ee075f6876e1af9b13760",
      "sizeBytes": 6196
    },
    {
      "group": "verification",
      "relativePath": "tests/test_load_simulation_contract.py",
      "sha256": "ef73d037ef37f838f600763fcba129119dfbc445290c616a94791218393ce59e",
      "sizeBytes": 970
    },
    {
      "group": "verification",
      "relativePath": "tests/test_local_job_deadlines.py",
      "sha256": "90cc27f7e44581ab101ae0d3a4229567360d24d6da6affc313d4e7555f8eac80",
      "sizeBytes": 11345
    },
    {
      "group": "verification",
      "relativePath": "tests/test_mcp_jsonrpc_protocol.py",
      "sha256": "9681be59711592b7b14199d70339d81002125694f4c549b3a54f41a1d707af42",
      "sizeBytes": 9284
    },
    {
      "group": "verification",
      "relativePath": "tests/test_mcp_tool_conformance.py",
      "sha256": "fa6471413296ffdbac198c1568b035b94210555daf62dfd93ae18f8a7af0ff88",
      "sizeBytes": 8401
    },
    {
      "group": "verification",
      "relativePath": "tests/test_model_discovery_live_stack.py",
      "sha256": "5bf7cbc3bcbd50ea95f118ccf53df5c2fc3153b1eee1c7f08786d6f5a866b988",
      "sizeBytes": 23649
    },
    {
      "group": "verification",
      "relativePath": "tests/test_model_manifest.py",
      "sha256": "cc76ec6495d284d731daa1c84ddc41c6ec0bfc03732616aa8a2403fde178446d",
      "sizeBytes": 47630
    },
    {
      "group": "verification",
      "relativePath": "tests/test_model_path_env_resolution.py",
      "sha256": "f606fc5fdbbc52c032a260c5dd204339f2657fa050d003ba075f12d079688bb3",
      "sizeBytes": 3228
    },
    {
      "group": "verification",
      "relativePath": "tests/test_ngra_object_schemas.py",
      "sha256": "9cf46e371430912de67311e198a022855abfb7d818caf93ead39cd238d0ea889",
      "sizeBytes": 7374
    },
    {
      "group": "verification",
      "relativePath": "tests/test_oecd_bridge.py",
      "sha256": "14818e145b0613f9cc90c19d6e964959984de1b2ef4b36be01be59ac0f0783bc",
      "sizeBytes": 98063
    },
    {
      "group": "verification",
      "relativePath": "tests/test_oecd_live_stack.py",
      "sha256": "d846d1a7f949b7621a088bff0fe363226aebd451ec26e363b8d0ed499a9370bd",
      "sizeBytes": 41564
    },
    {
      "group": "verification",
      "relativePath": "tests/test_packaged_adapter_namespace.py",
      "sha256": "5c1d6cc7d36940d8c5183c9a1dcdc160f3e74abba165fb9f535de4715165286a",
      "sizeBytes": 1217
    },
    {
      "group": "verification",
      "relativePath": "tests/test_packaged_contract_artifacts.py",
      "sha256": "d32b073041a4c11bd976648cf31672de47276dcb03009522acce2a367275b18e",
      "sizeBytes": 5841
    },
    {
      "group": "verification",
      "relativePath": "tests/test_packaged_mcp_namespace.py",
      "sha256": "ff949371baef9931272b09a569d21062b9df08fd38da7a95307662e5c3c8fc8c",
      "sizeBytes": 2492
    },
    {
      "group": "verification",
      "relativePath": "tests/test_packaged_resource_routes.py",
      "sha256": "0cb7bd22a711c485c7e7484dff3404bbc6c858ae0d4e24b3fb61cfd7d1bec2de",
      "sizeBytes": 4369
    },
    {
      "group": "verification",
      "relativePath": "tests/test_packaged_tool_registry.py",
      "sha256": "a8b8787df18ca23023210917e29c17b3c9795b9f9302b9aa9dea4ec814811f3b",
      "sizeBytes": 2083
    },
    {
      "group": "verification",
      "relativePath": "tests/test_parameter_bounds.py",
      "sha256": "caf1747ddc4d11d53609d2baa426f939fd4c423f618015eca8c3258fbe5fefab",
      "sizeBytes": 4544
    },
    {
      "group": "verification",
      "relativePath": "tests/test_parameter_governance.py",
      "sha256": "5732851b0aa2ddb6557e19ac53da03e7adac7344acd2bb4fa75d3cb39d55de67",
      "sizeBytes": 8871
    },
    {
      "group": "verification",
      "relativePath": "tests/test_public_release_preflight_script.py",
      "sha256": "5e83718c3f39ddcf12dcecc6de1bcce8391ed9afaf486374d18355f8ff5758a0",
      "sizeBytes": 3460
    },
    {
      "group": "verification",
      "relativePath": "tests/test_regulatory_goldset_analysis.py",
      "sha256": "54e6d77912b949efdd2c5f029cb37e7322f3852b5390e6a5349c4bf3d0b790f2",
      "sizeBytes": 7730
    },
    {
      "group": "verification",
      "relativePath": "tests/test_regulatory_goldset_manifest.py",
      "sha256": "2ec1e05aa31b756a0f687f0917174f6d96f2061fd4d2446f27e4e07e24e8b929",
      "sizeBytes": 1659
    },
    {
      "group": "verification",
      "relativePath": "tests/test_release_metadata.py",
      "sha256": "6e7213203360cf196a5303252ea0e0b3a8cb19e45ae31e506cccbace2774152c",
      "sizeBytes": 5123
    },
    {
      "group": "verification",
      "relativePath": "tests/test_release_readiness_script.py",
      "sha256": "09c9cfd55b9f7a24d2aa4c9d22d77b8a85c87fa413e2144a5ad3008b73ac2a2d",
      "sizeBytes": 3535
    },
    {
      "group": "verification",
      "relativePath": "tests/test_resource_quota.py",
      "sha256": "282f07dd6d6a4d9acfe84a8f71bf6c8351ab687912a5639e0d5c72dacd1ea02c",
      "sizeBytes": 3759
    },
    {
      "group": "verification",
      "relativePath": "tests/test_review_signoff.py",
      "sha256": "5fcecb6df471c9d4489211724405179375515899c4b7e1dd9c2659199c4ba08c",
      "sizeBytes": 20505
    },
    {
      "group": "verification",
      "relativePath": "tests/test_reviewer_advisory.py",
      "sha256": "834339a0df264360cee353821996c16ebd1aa7a6a9dc074afcc7c4fd60908555",
      "sizeBytes": 1010
    },
    {
      "group": "verification",
      "relativePath": "tests/test_run_parameter_consistency_check.py",
      "sha256": "1de02cccde3389e7834700db0357f05608e15ad22b6633174fb4a0b8496a6340",
      "sizeBytes": 4584
    },
    {
      "group": "verification",
      "relativePath": "tests/test_runtime_security_live_stack.py",
      "sha256": "671dca50573876e58f3c94159d1900aaba4c9a8c472c397e5fe834fd5799ba3b",
      "sizeBytes": 13961
    },
    {
      "group": "verification",
      "relativePath": "tests/test_s3_audit_smoke_script.py",
      "sha256": "4d91bde9058c3d15aca8a059e58e68fef18ce3107181e62096d49786da053d63",
      "sizeBytes": 2424
    },
    {
      "group": "verification",
      "relativePath": "tests/test_security_posture.py",
      "sha256": "449f6de0f44c616d7a417731ad4d45e92905e6c8f7732b5a2887a818270534a7",
      "sizeBytes": 6761
    },
    {
      "group": "verification",
      "relativePath": "tests/test_sensitivity_analysis.py",
      "sha256": "e1596572389b40281297af1bdf7abe3debe7532fe46b57ca21f2627857a47cf2",
      "sizeBytes": 4642
    },
    {
      "group": "verification",
      "relativePath": "tests/test_sweep_review.py",
      "sha256": "ed98ed5372059046874b28aca380996a686e4fae66d832cc621ab4fa406602bf",
      "sizeBytes": 8279
    },
    {
      "group": "verification",
      "relativePath": "tests/test_trust_surface.py",
      "sha256": "f431221584bffa69523fd5bd08f12038228ca248fadbe47a2c7ea5e967b7f243",
      "sizeBytes": 8088
    },
    {
      "group": "verification",
      "relativePath": "tests/test_validate_model_manifests_script.py",
      "sha256": "41962cc5f845146c5ceefb9b73d6e8cf35002ff2625f24f284d982a1cc73fa19",
      "sizeBytes": 6712
    },
    {
      "group": "verification",
      "relativePath": "tests/test_workspace_model_smoke_script.py",
      "sha256": "205c8fa0764954f2645e6ce5cd842775c781639ed589cfb8c9c4b56e22e10094",
      "sizeBytes": 1795
    },
    {
      "group": "verification",
      "relativePath": "tests/fixtures/ospsuite/illustrative_example.pkml",
      "sha256": "1ab7042621461d1d8f723ec1f378de03cce398d8a053359ec4e46b959a9f298c",
      "sizeBytes": 66
    },
    {
      "group": "verification",
      "relativePath": "tests/fixtures/ospsuite/illustrative_example.profile.json",
      "sha256": "ce08e23af359f53ca9ed61d7733f691c1db41f65e8aa36ef4572a7abf57091fa",
      "sizeBytes": 479
    },
    {
      "group": "verification",
      "relativePath": "tests/governance/conftest.py",
      "sha256": "8ae70e68f0bf7b966746cfccdf18206eb39dcdcb4bfeabdae3b9b26676103dd3",
      "sizeBytes": 159
    },
    {
      "group": "verification",
      "relativePath": "tests/governance/test_scientific_invariants_adversarial.py",
      "sha256": "c46127486733be54329af767c7e2f9812501f8864a40d18e9258d9496ec74ff1",
      "sizeBytes": 6137
    },
    {
      "group": "verification",
      "relativePath": "tests/governance/test_source_contract_guard.py",
      "sha256": "f60ed64ff04462c17af0f0c64e715b65816b7f898fabcea3dd6c2066825c2633",
      "sizeBytes": 4125
    },
    {
      "group": "verification",
      "relativePath": "tests/governance/test_spine_projection_golden.py",
      "sha256": "98078fc9ef58c2b54c2e60969a4c42f2578231e690d70cc2f836dee2f63d1674",
      "sizeBytes": 4504
    },
    {
      "group": "verification",
      "relativePath": "tests/unit/test_adapter_interface.py",
      "sha256": "ea8ff31d6714576dce67df4e480a4b7d35947d507614e2c1621c9b08ec9632e9",
      "sizeBytes": 3673
    },
    {
      "group": "verification",
      "relativePath": "tests/unit/test_startup_rehydration.py",
      "sha256": "3c9b4470e1c7218b90438c34bd8cb99ca6e25dd4bc1911b91d9ceea7cc1cfcba",
      "sizeBytes": 4219
    },
    {
      "group": "verification",
      "relativePath": "tests/unit/test_subprocess_adapter.py",
      "sha256": "9030315f50274036fd4943f490d9a8856eb384b34aebd1179d7d946c5bbd6b3c",
      "sizeBytes": 16625
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/VENDORED_FROM.json",
      "sha256": "44667cd2f2286ba7dd0f0241a7b4163057ec293f5423270c90f4862cbd27a647",
      "sizeBytes": 7706
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/index.mjs",
      "sha256": "0876da8b30ea001b042585b4699cdaa295edcdc1136f653cf4db80821bee8738",
      "sizeBytes": 1141
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/policy-validator.mjs",
      "sha256": "ba07c9fbecfa4c5ebc61a03140af9411d79ab4e445dd7801b93552afb4b8b84c",
      "sizeBytes": 150397
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/run-policy.mjs",
      "sha256": "f6e3e4e912766fd0832c6c3c671b52e6ca4b8c2c8f06466d04f050b8b30a7899",
      "sizeBytes": 2529
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schema-manifest.json",
      "sha256": "1dd993b70eb09ee422d553c4fa48725e83f655e108f58bc5c3494ae84bde6985",
      "sizeBytes": 17052
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/core/AiModelUseRecord.v1.schema.json",
      "sha256": "8839ddd517911fca4dd5eaa5ce7b96ed5fdf3530ecf1d885eece18383ac07ad4",
      "sizeBytes": 4835
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/core/ApplicabilityBoundary.v1.schema.json",
      "sha256": "b4cc8be1863001681d417a275d5a3ba513e3b03083d23d26aa18fd10b1544061",
      "sizeBytes": 1535
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/core/AssessmentRun.v1.schema.json",
      "sha256": "7c0250385115b5719cde18fff7f78f55914116775072d36b91eca3a73e75fbbd",
      "sizeBytes": 2200
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/core/AuditTraceRef.v1.schema.json",
      "sha256": "a1b48f1eae859ccb09d6a1b41600d4bdd44400f52b80208c85f48c1c335c49aa",
      "sizeBytes": 1092
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/core/ChemicalIdentity.v1.schema.json",
      "sha256": "89716c50f023a7ef1cb2cf299382077f4587c8f604d0a3f0e1d66f739d81d607",
      "sizeBytes": 2147
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/core/ClaimRecord.v1.schema.json",
      "sha256": "7de8ae4fb242eb3eabd9b953341a73b1dc8547a6a0637598e6fd71a39ee51df2",
      "sizeBytes": 2839
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/core/ClaimTransitionPolicy.v1.schema.json",
      "sha256": "b99e0a45e45dfb9d63e169ba1b01a8e76a1478a84aba209e458086708d1d07b8",
      "sizeBytes": 1899
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/core/ConfidenceCeiling.v1.schema.json",
      "sha256": "8d7e3d467a9eed312dcefb337e0226a35739810ee7479e1b15422f0acdc1a7e1",
      "sizeBytes": 1390
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/core/DataRightsPolicy.v1.schema.json",
      "sha256": "612871e3c8b9bc50e0276b298ab30f3f2e215fd52ebfa5f783aec1c06329c64c",
      "sizeBytes": 1498
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/core/DecisionContext.v1.schema.json",
      "sha256": "c2718cc20247831d95301c5b9989b531aae71d33a5c587702bf04c498bb7ff14",
      "sizeBytes": 1426
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/core/EvidenceAdmissibility.v1.schema.json",
      "sha256": "9b9640d394dde072c2a1117c70c7b1b64af0f787d663488fb03e06f89c92bb80",
      "sizeBytes": 1084
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/core/EvidenceAnchor.v1.schema.json",
      "sha256": "fd0a692d79e45e86fec72eeb0f5976316d9d225014d286ebf38f768726c7124f",
      "sizeBytes": 1761
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/core/HandoffEnvelope.v1.schema.json",
      "sha256": "5f73bfc1bbc64cb6b85d853be31457942b499102ea225e898f49065a6dcc7462",
      "sizeBytes": 1936
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/core/HumanReviewRecord.v1.schema.json",
      "sha256": "cb3aa0d7f9abe59b7fd140a3cc1f229841512e0bbb514b7ee8f6fe058a4f3b90",
      "sizeBytes": 1669
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/core/MeasurementValue.v1.schema.json",
      "sha256": "680e32cd14718f3edfe55dff9ed611ac350d55d018868ee820cf5c120508e325",
      "sizeBytes": 1826
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/core/NonClaimBoundary.v1.schema.json",
      "sha256": "d0be4f4eef6b441eb18ded660bac8b533182d75ad2526d189274bda0f0b771d3",
      "sizeBytes": 1126
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/core/ProvenanceBundle.v1.schema.json",
      "sha256": "336d1f52417a7e1fd0e604860d89f8c5cb1954a67285b7dd8d51c64f2d0b80b0",
      "sizeBytes": 4154
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/core/ReleaseVisibilityPolicy.v1.schema.json",
      "sha256": "0d7f486f9171e41f50f834f8ad4482f56864eb9f5e848d6fcecc8d05b4a032cd",
      "sizeBytes": 1811
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/core/ReviewState.v1.schema.json",
      "sha256": "55f89701476e42b7b1e302911ad172101ba1ab2940065e81ba844316aafc8263",
      "sizeBytes": 1823
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/core/ReviewerAttestation.v1.schema.json",
      "sha256": "0d167131eefcbf8543d24b758d4dd3b3319eb61ea91a4b2ba612e612b6ee6cac",
      "sizeBytes": 1761
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/core/SemanticLossEvent.v1.schema.json",
      "sha256": "7acfe054a96b14bb665d45fa021885f4853bb08dc178c4dfe83c3bec49b92cbd",
      "sizeBytes": 1196
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/core/ToxMcpObject.v1.schema.json",
      "sha256": "741a7029ea7e59545621612389627f8b1d4c5ff13acc4ed6141f85377a20aef9",
      "sizeBytes": 2932
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/core/UncertaintyRecord.v1.schema.json",
      "sha256": "0b2e5eccb5d084e0b11d8a3b0a35e44e57cea34017d2ea2d1fb3f8e3a70435d8",
      "sizeBytes": 1635
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/AssayStudyQuality.v1.schema.json",
      "sha256": "ca357adb41956e5e75ded80a9507c6b3a7cedd9ada6fe0cb8ed4065938fc0fd1",
      "sizeBytes": 2402
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/AuditEventChain.v1.schema.json",
      "sha256": "6a317bbddee6bb91f0ce7c316874d99dd65af26cd1bc5dade54483e83204692e",
      "sizeBytes": 2919
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/BioactivityExposureRatioRecord.v1.schema.json",
      "sha256": "d8297596953db4c185f6c1f23d004ecfbc7a91cc3f7ba7740858e57db9f297af",
      "sizeBytes": 3175
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/BioactivityObservation.v1.schema.json",
      "sha256": "2341255e52302c8b650628b8fa1c9e2425b4ae1e39b16551d417e3232b8784e5",
      "sizeBytes": 5354
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/BioactivityPodReadiness.v1.schema.json",
      "sha256": "81784e55e687eb50815029afe31f95f22cd92ec40db673722d2c7c4caff7a4d5",
      "sizeBytes": 2420
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/ComparabilityQualification.v1.schema.json",
      "sha256": "25870f2923cc548911e9b52d10e964d26bf2db7744ec68f7e8836aa7cee7fb20",
      "sizeBytes": 2890
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/ConcentrationResponseDesign.v1.schema.json",
      "sha256": "34add0d5d1056e4a2121c3de011d189fa0659d68ccd641f7a0106828c16b51ef",
      "sizeBytes": 2329
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/ExposureScenarioContext.v1.schema.json",
      "sha256": "6cf8290554cd2b2399a45781761cfcd51ecfb7ed38e374a96af5ef9342924143",
      "sizeBytes": 2349
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/FreeConcentrationCorrection.v1.schema.json",
      "sha256": "a2bdca8e3f55c9d4704256b368498009b97fe878b75b94dd7772e5d520328595",
      "sizeBytes": 3007
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/IataStrategyDecision.v1.schema.json",
      "sha256": "5a1c99c69c1a8927703a08e0c8d6a4860e6afde25e4899ff024143fb434976c5",
      "sizeBytes": 3920
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/InternalExposureSummary.v1.schema.json",
      "sha256": "665117f5b27fc2bb329b6c5a86c9c81701d36144490fe6f37a68e64492e6dee0",
      "sizeBytes": 4059
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/ModifierEvidenceLane.v1.schema.json",
      "sha256": "378d21164f8fb2857c32c5f196472fb2876aa8dc3aa2a7430cf642658c3bc923",
      "sizeBytes": 2582
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/PointOfDepartureRecord.v1.schema.json",
      "sha256": "3d0be59dcdddf4c63b1f0d8deb48db1afacc74e5ebe9e4a41bb94295cc3a237b",
      "sizeBytes": 4701
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/PopulationProfile.v1.schema.json",
      "sha256": "c356d235cb7f9bf3c3ad61b53f81547ccd62168e2afde4e4cacd71b23854fdbc",
      "sizeBytes": 2429
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/ReadAcrossJustification.v1.schema.json",
      "sha256": "9b0fe802f376af99e355f65c72e1c5c2646becfe15a56dbb42cb9151a48ee876",
      "sizeBytes": 3424
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/ReplicateDesign.v1.schema.json",
      "sha256": "d0bb3b1156da2675e3763622585c17210347625d3dbd31ea4693020898a0e559",
      "sizeBytes": 1637
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/ReverseDosimetryRecord.v1.schema.json",
      "sha256": "78c469fc35f9d946485c9063e240ec244d5a42992af91c267ac16d9b06cd8f12",
      "sizeBytes": 3003
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/RouteDoseEstimate.v1.schema.json",
      "sha256": "05634b6fbce322ed1da6060ac42910220c3152f45cd126a5dff492428559583e",
      "sizeBytes": 2900
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/SchemaSignature.v1.schema.json",
      "sha256": "0e66ab5f7039832643c3a37f038ddb6da94d781f0ddd7e65e75e15aac1a0367b",
      "sizeBytes": 2289
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/SensitiveDescriptorPolicy.v1.schema.json",
      "sha256": "51fa28e3d5f92d87e1219eb4aa8f3788341665126478abde257f9eb108cc73d8",
      "sizeBytes": 2162
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/SpineBenchmarkRunEvidenceOverlay.v1.schema.json",
      "sha256": "87fa2594d5135cdf45748ca448df0f6f29f7a23c372e7410bf675c5a2e2e3ba2",
      "sizeBytes": 2538
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/SpineBenchmarkSuiteEvidenceOverlay.v1.schema.json",
      "sha256": "27591b135e4c9d810450a93e761c85d5b336a8b337c01fcbc205b99233ba9cc6",
      "sizeBytes": 2245
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/SpineReleaseReadinessEvidenceOverlay.v1.schema.json",
      "sha256": "5804582a46db8df92bb6633273397740f26543d3d8a83f55d0f0e28f4c8fc5e6",
      "sizeBytes": 3643
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/SubgroupComparison.v1.schema.json",
      "sha256": "a4056ff2ca716317f1a4250d1d69fb5358303072e39e7f7f5a2618989694032e",
      "sizeBytes": 2501
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/SubgroupDefinition.v1.schema.json",
      "sha256": "0d0a45d1a858cee40eef7698cb32de7d6f7a386429bdb687106290901332c166",
      "sizeBytes": 2234
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/SubgroupReviewPacket.v1.schema.json",
      "sha256": "1977ca1d574a1689ba659530983dcf4bd9f138096d0eae13e57d1618a13ae081",
      "sizeBytes": 3262
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/SusceptibilitySummary.v1.schema.json",
      "sha256": "166b57ca09fc0c2b21836d91161f3b46b7dfe5a5f85129bd2cea445de13fd6b8",
      "sizeBytes": 3276
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/TKParameterProvenance.v1.schema.json",
      "sha256": "a5f0738619e8e7d7377262b29539e5f08a04738550c6490d0b6bf205bbc2d003",
      "sizeBytes": 2178
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/TransportCapability.v1.schema.json",
      "sha256": "3d1cdeed5b2e03dc61dd5ffb77628d06339584eb3e0b965282127687fc968919",
      "sizeBytes": 5042
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/ValidationEvidenceBundle.v1.schema.json",
      "sha256": "146293512c72c783b1f0208334cedfdd47ba1bed62d219f05fc6d564324d264d",
      "sizeBytes": 3831
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/VariabilityDimension.v1.schema.json",
      "sha256": "1654215cbca571f82a064f68c151ea960faa75b6341de13c337d189937240fc4",
      "sizeBytes": 2130
    },
    {
      "group": "root",
      "relativePath": "vendor/schema-spine/schemas/domain/WeightOfEvidenceEvaluation.v1.schema.json",
      "sha256": "52a886dbc0175e80eaa798f7ba28d2430fb5cdd0ff3d80ea6e99868dc66f7fa3",
      "sizeBytes": 3387
    }
  ],
  "groupCounts": {
    "container": 3,
    "contract": 17,
    "documentation": 81,
    "governance": 10,
    "operations": 34,
    "root": 121,
    "source": 122,
    "verification": 63
  },
  "id": "pbpk-release-bundle-manifest.v1",
  "packageVersion": "0.5.1",
  "selectionPolicy": {
    "acyclicIntegrityExclusions": [
      "docs/architecture/release_bundle_manifest.json",
      "docs/architecture/contract_manifest.json",
      "src/mcp_bridge/contract/artifacts.py"
    ],
    "excludedPatterns": [
      ".git",
      ".mypy_cache",
      ".pytest_cache",
      ".ruff_cache",
      "__pycache__",
      ".tox",
      ".nox",
      ".venv",
      "venv",
      "env",
      ".tmp_codex_*",
      ".tmp_ci_venv",
      ".DS_Store",
      "OECD_PBPK_guidelines.pdf",
      "cisplatin_*.pdf",
      "cisplatin_oecd_standard_report.pdf",
      "build",
      "dist",
      "*.egg-info",
      "var",
      "reports",
      "output",
      "tmp",
      "private_models",
      "figures",
      "downloads",
      "extracted",
      "~"
    ],
    "mode": "staged-source-tree-equivalent"
  },
  "totalBytes": 4754785
}
"""

_SCHEMA_JSON = {
    'assessmentContext.v1': r"""
{
  "$defs": {
    "backend": {
      "enum": [
        "ospsuite",
        "rxode2",
        "external-import"
      ],
      "type": "string"
    },
    "selectionTriplet": {
      "additionalProperties": true,
      "properties": {
        "declared": {
          "type": [
            "string",
            "null"
          ]
        },
        "effective": {
          "type": [
            "string",
            "null"
          ]
        },
        "requested": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "effective"
      ],
      "type": "object"
    },
    "stringArray": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "$id": "https://raw.githubusercontent.com/ToxMCP/pbpk-mcp/main/schemas/assessmentContext.v1.json",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": true,
  "description": "PBPK-side context-alignment object emitted by PBPK MCP.",
  "properties": {
    "assessmentBoundary": {
      "const": "pbpk-context-alignment-only"
    },
    "backend": {
      "$ref": "#/$defs/backend"
    },
    "contextOfUse": {
      "additionalProperties": true,
      "properties": {
        "decisionContext": {
          "$ref": "#/$defs/selectionTriplet"
        },
        "regulatoryUse": {
          "$ref": "#/$defs/selectionTriplet"
        },
        "scientificPurpose": {
          "$ref": "#/$defs/selectionTriplet"
        }
      },
      "required": [
        "regulatoryUse",
        "scientificPurpose",
        "decisionContext"
      ],
      "type": "object"
    },
    "decisionBoundary": {
      "const": "no-ngra-decision-policy"
    },
    "domain": {
      "additionalProperties": true,
      "properties": {
        "compound": {
          "$ref": "#/$defs/selectionTriplet"
        },
        "lifeStage": {
          "$ref": "#/$defs/selectionTriplet"
        },
        "population": {
          "$ref": "#/$defs/selectionTriplet"
        },
        "route": {
          "$ref": "#/$defs/selectionTriplet"
        },
        "species": {
          "$ref": "#/$defs/selectionTriplet"
        }
      },
      "required": [
        "species",
        "route",
        "lifeStage",
        "population",
        "compound"
      ],
      "type": "object"
    },
    "doseScenario": {
      "additionalProperties": true,
      "type": [
        "object",
        "null"
      ]
    },
    "objectId": {
      "minLength": 1,
      "type": "string"
    },
    "objectType": {
      "const": "assessmentContext.v1"
    },
    "populationSupport": {
      "additionalProperties": true,
      "properties": {
        "extrapolationPolicy": {
          "type": [
            "string",
            "null"
          ]
        },
        "supportedGenotypesOrPhenotypes": {
          "$ref": "#/$defs/stringArray"
        },
        "supportedLifeStages": {
          "$ref": "#/$defs/stringArray"
        },
        "supportedPhysiologyContexts": {
          "$ref": "#/$defs/stringArray"
        },
        "supportedSpecies": {
          "$ref": "#/$defs/stringArray"
        },
        "variabilityRepresentation": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "type": [
        "object",
        "null"
      ]
    },
    "simulationId": {
      "type": [
        "string",
        "null"
      ]
    },
    "sourcePlatform": {
      "type": [
        "string",
        "null"
      ]
    },
    "supports": {
      "additionalProperties": true,
      "properties": {
        "decisionRecommendation": {
          "type": "boolean"
        },
        "declaredProfileComparison": {
          "type": "boolean"
        },
        "requestContextAlignment": {
          "type": "boolean"
        },
        "typedNgraHandoff": {
          "type": "boolean"
        }
      },
      "required": [
        "declaredProfileComparison",
        "requestContextAlignment",
        "typedNgraHandoff",
        "decisionRecommendation"
      ],
      "type": "object"
    },
    "targetOutput": {
      "additionalProperties": true,
      "properties": {
        "declared": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "requested": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "requested",
        "declared"
      ],
      "type": "object"
    },
    "validationDecision": {
      "type": [
        "string",
        "null"
      ]
    },
    "workflowRole": {
      "additionalProperties": true,
      "properties": {
        "downstreamOutputs": {
          "$ref": "#/$defs/stringArray"
        },
        "nonGoals": {
          "$ref": "#/$defs/stringArray"
        },
        "role": {
          "type": [
            "string",
            "null"
          ]
        },
        "upstreamDependencies": {
          "$ref": "#/$defs/stringArray"
        },
        "workflow": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "type": [
        "object",
        "null"
      ]
    }
  },
  "required": [
    "objectType",
    "objectId",
    "backend",
    "assessmentBoundary",
    "decisionBoundary",
    "contextOfUse",
    "domain",
    "targetOutput",
    "supports"
  ],
  "title": "assessmentContext.v1",
  "type": "object"
}
""",
    'berInputBundle.v1': r"""
{
  "$defs": {
    "backend": {
      "enum": [
        "ospsuite",
        "rxode2",
        "external-import"
      ],
      "type": "string"
    },
    "lineageFlags": {
      "additionalProperties": true,
      "properties": {
        "internalExposureBridgingMethod": {
          "type": [
            "string",
            "null"
          ]
        },
        "internalExposureOriginClassification": {
          "type": [
            "string",
            "null"
          ]
        },
        "internalExposurePrimarySourceVerified": {
          "type": [
            "boolean",
            "null"
          ]
        },
        "internalExposureReviewOnly": {
          "type": "boolean"
        },
        "internalExposureSourceChainLength": {
          "minimum": 0,
          "type": "integer"
        },
        "podOriginClassification": {
          "type": [
            "string",
            "null"
          ]
        },
        "podPrimarySourceVerified": {
          "type": [
            "boolean",
            "null"
          ]
        },
        "podReviewOnly": {
          "type": "boolean"
        },
        "podSourceChainLength": {
          "minimum": 0,
          "type": "integer"
        }
      },
      "type": [
        "object",
        "null"
      ]
    },
    "stringArray": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "trueDoseAdjustment": {
      "additionalProperties": true,
      "properties": {
        "applied": {
          "type": "boolean"
        },
        "basis": {
          "type": [
            "string",
            "null"
          ]
        },
        "summary": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "applied"
      ],
      "type": "object"
    }
  },
  "$id": "https://raw.githubusercontent.com/ToxMCP/pbpk-mcp/main/schemas/berInputBundle.v1.json",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": true,
  "description": "Thin BER-ready PBPK-side handoff bundle emitted by PBPK MCP.",
  "properties": {
    "assessmentBoundary": {
      "const": "external-ber-calculation-only"
    },
    "backend": {
      "$ref": "#/$defs/backend"
    },
    "blockingReasons": {
      "$ref": "#/$defs/stringArray"
    },
    "comparisonMetric": {
      "minLength": 1,
      "type": "string"
    },
    "decisionBoundary": {
      "const": "ber-calculation-and-decision-owned-by-external-orchestrator"
    },
    "decisionOwner": {
      "const": "external-orchestrator"
    },
    "internalExposureEstimateRef": {
      "type": [
        "string",
        "null"
      ]
    },
    "internalExposureMetric": {
      "additionalProperties": true,
      "properties": {
        "metric": {
          "minLength": 1,
          "type": "string"
        },
        "outputPath": {
          "type": [
            "string",
            "null"
          ]
        },
        "unit": {
          "type": [
            "string",
            "null"
          ]
        },
        "value": {
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "metric",
        "value",
        "outputPath"
      ],
      "type": [
        "object",
        "null"
      ]
    },
    "lineageFlags": {
      "$ref": "#/$defs/lineageFlags"
    },
    "objectId": {
      "minLength": 1,
      "type": "string"
    },
    "objectType": {
      "const": "berInputBundle.v1"
    },
    "podMetadata": {
      "additionalProperties": true,
      "properties": {
        "basis": {
          "type": [
            "string",
            "null"
          ]
        },
        "metric": {
          "type": [
            "string",
            "null"
          ]
        },
        "ref": {
          "type": [
            "string",
            "null"
          ]
        },
        "source": {
          "type": [
            "string",
            "null"
          ]
        },
        "summary": {
          "type": [
            "string",
            "null"
          ]
        },
        "unit": {
          "type": [
            "string",
            "null"
          ]
        },
        "value": {
          "type": [
            "number",
            "null"
          ]
        }
      },
      "type": "object"
    },
    "podRef": {
      "type": [
        "string",
        "null"
      ]
    },
    "pointOfDepartureReferenceRef": {
      "type": [
        "string",
        "null"
      ]
    },
    "qualificationSummaryRef": {
      "type": [
        "string",
        "null"
      ]
    },
    "requiredExternalInputs": {
      "$ref": "#/$defs/stringArray"
    },
    "simulationId": {
      "type": [
        "string",
        "null"
      ]
    },
    "sourcePlatform": {
      "type": [
        "string",
        "null"
      ]
    },
    "status": {
      "enum": [
        "ready-for-external-ber-calculation",
        "incomplete"
      ],
      "type": "string"
    },
    "supports": {
      "additionalProperties": true,
      "properties": {
        "decisionRecommendation": {
          "type": "boolean"
        },
        "externalBerCalculation": {
          "type": "boolean"
        },
        "externalPodReferenceAttached": {
          "type": "boolean"
        },
        "internalExposureMetricAttached": {
          "type": "boolean"
        },
        "trueDoseMetadataAttached": {
          "type": "boolean"
        }
      },
      "required": [
        "internalExposureMetricAttached",
        "externalPodReferenceAttached",
        "trueDoseMetadataAttached",
        "externalBerCalculation",
        "decisionRecommendation"
      ],
      "type": "object"
    },
    "trueDoseAdjustment": {
      "$ref": "#/$defs/trueDoseAdjustment"
    },
    "trueDoseAdjustmentApplied": {
      "type": "boolean"
    },
    "uncertaintySummaryRef": {
      "type": [
        "string",
        "null"
      ]
    },
    "warnings": {
      "$ref": "#/$defs/stringArray"
    }
  },
  "required": [
    "objectType",
    "objectId",
    "backend",
    "assessmentBoundary",
    "decisionBoundary",
    "decisionOwner",
    "status",
    "comparisonMetric",
    "trueDoseAdjustment",
    "trueDoseAdjustmentApplied",
    "supports",
    "requiredExternalInputs",
    "blockingReasons"
  ],
  "title": "berInputBundle.v1",
  "type": "object"
}
""",
    'internalExposureEstimate.v1': r"""
{
  "$defs": {
    "backend": {
      "enum": [
        "ospsuite",
        "rxode2",
        "external-import"
      ],
      "type": "string"
    },
    "nullableStringArray": {
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "outputSummary": {
      "additionalProperties": true,
      "properties": {
        "auc0Tlast": {
          "type": [
            "number",
            "null"
          ]
        },
        "aucUnitBasis": {
          "type": [
            "string",
            "null"
          ]
        },
        "cmax": {
          "type": [
            "number",
            "null"
          ]
        },
        "outputPath": {
          "type": [
            "string",
            "null"
          ]
        },
        "pointCount": {
          "minimum": 0,
          "type": "integer"
        },
        "tmax": {
          "type": [
            "number",
            "null"
          ]
        },
        "unit": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "outputPath",
        "pointCount",
        "cmax",
        "tmax",
        "auc0Tlast",
        "aucUnitBasis"
      ],
      "type": "object"
    },
    "stringArray": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "$id": "https://raw.githubusercontent.com/ToxMCP/pbpk-mcp/main/schemas/internalExposureEstimate.v1.json",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": true,
  "description": "PBPK-side deterministic internal-exposure estimate emitted by PBPK MCP.",
  "properties": {
    "analyte": {
      "type": [
        "string",
        "null"
      ]
    },
    "assessmentBoundary": {
      "const": "pbpk-side-internal-exposure-estimate-only"
    },
    "backend": {
      "$ref": "#/$defs/backend"
    },
    "bridgingMethod": {
      "type": [
        "string",
        "null"
      ]
    },
    "candidateOutputCount": {
      "minimum": 0,
      "type": "integer"
    },
    "candidateOutputs": {
      "items": {
        "$ref": "#/$defs/outputSummary"
      },
      "type": "array"
    },
    "candidateOutputsTruncated": {
      "type": [
        "boolean",
        "null"
      ]
    },
    "decisionBoundary": {
      "const": "no-ngra-decision-policy"
    },
    "distribution": {
      "additionalProperties": true,
      "type": [
        "object",
        "null"
      ]
    },
    "doseScenario": {
      "additionalProperties": true,
      "type": [
        "object",
        "null"
      ]
    },
    "objectId": {
      "minLength": 1,
      "type": "string"
    },
    "objectType": {
      "const": "internalExposureEstimate.v1"
    },
    "originClassification": {
      "type": [
        "string",
        "null"
      ]
    },
    "population": {
      "type": [
        "string",
        "null"
      ]
    },
    "primarySourceVerified": {
      "type": [
        "boolean",
        "null"
      ]
    },
    "requestedTargetOutput": {
      "type": [
        "string",
        "null"
      ]
    },
    "resultsId": {
      "type": [
        "string",
        "null"
      ]
    },
    "route": {
      "type": [
        "string",
        "null"
      ]
    },
    "selectedOutput": {
      "additionalProperties": true,
      "properties": {
        "auc0Tlast": {
          "type": [
            "number",
            "null"
          ]
        },
        "aucUnitBasis": {
          "type": [
            "string",
            "null"
          ]
        },
        "cmax": {
          "type": [
            "number",
            "null"
          ]
        },
        "outputPath": {
          "type": [
            "string",
            "null"
          ]
        },
        "pointCount": {
          "minimum": 0,
          "type": "integer"
        },
        "tmax": {
          "type": [
            "number",
            "null"
          ]
        },
        "unit": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "outputPath",
        "pointCount",
        "cmax",
        "tmax",
        "auc0Tlast",
        "aucUnitBasis"
      ],
      "type": [
        "object",
        "null"
      ]
    },
    "selectionReason": {
      "type": [
        "string",
        "null"
      ]
    },
    "selectionStatus": {
      "type": [
        "string",
        "null"
      ]
    },
    "simulationId": {
      "type": [
        "string",
        "null"
      ]
    },
    "source": {
      "minLength": 1,
      "type": "string"
    },
    "sourceChain": {
      "$ref": "#/$defs/nullableStringArray"
    },
    "sourcePlatform": {
      "type": [
        "string",
        "null"
      ]
    },
    "species": {
      "type": [
        "string",
        "null"
      ]
    },
    "status": {
      "enum": [
        "available",
        "not-available"
      ],
      "type": "string"
    },
    "supports": {
      "additionalProperties": true,
      "properties": {
        "decisionRecommendation": {
          "type": "boolean"
        },
        "deterministicMetricSelection": {
          "type": "boolean"
        },
        "externalBerHandoff": {
          "type": "boolean"
        },
        "populationDistributionSummary": {
          "type": "boolean"
        }
      },
      "required": [
        "deterministicMetricSelection",
        "populationDistributionSummary",
        "externalBerHandoff",
        "decisionRecommendation"
      ],
      "type": "object"
    },
    "underlyingPrimarySourceRef": {
      "type": [
        "string",
        "null"
      ]
    },
    "warnings": {
      "$ref": "#/$defs/stringArray"
    }
  },
  "required": [
    "objectType",
    "objectId",
    "backend",
    "assessmentBoundary",
    "decisionBoundary",
    "status",
    "source",
    "candidateOutputCount",
    "candidateOutputs",
    "supports",
    "warnings"
  ],
  "title": "internalExposureEstimate.v1",
  "type": "object"
}
""",
    'pbpkQualificationSummary.v1': r"""
{
  "$defs": {
    "backend": {
      "enum": [
        "ospsuite",
        "rxode2",
        "external-import"
      ],
      "type": "string"
    },
    "stringArray": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "$id": "https://raw.githubusercontent.com/ToxMCP/pbpk-mcp/main/schemas/pbpkQualificationSummary.v1.json",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": true,
  "description": "PBPK-side qualification summary emitted by PBPK MCP.",
  "properties": {
    "assessmentBoundary": {
      "enum": [
        "pbpk-execution-and-qualification-substrate-only",
        "external-pbpk-normalization-only"
      ],
      "type": "string"
    },
    "backend": {
      "$ref": "#/$defs/backend"
    },
    "cautionSummary": {
      "additionalProperties": true,
      "properties": {
        "advisoryCount": {
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "blockingCount": {
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "blockingRecommended": {
          "type": [
            "boolean",
            "null"
          ]
        },
        "cautions": {
          "items": {
            "additionalProperties": true,
            "properties": {
              "cautionType": {
                "type": [
                  "string",
                  "null"
                ]
              },
              "code": {
                "type": [
                  "string",
                  "null"
                ]
              },
              "currentStatus": {
                "type": [
                  "string",
                  "null"
                ]
              },
              "handling": {
                "type": [
                  "string",
                  "null"
                ]
              },
              "message": {
                "type": [
                  "string",
                  "null"
                ]
              },
              "requiresHumanReview": {
                "type": [
                  "boolean",
                  "null"
                ]
              },
              "scope": {
                "type": [
                  "string",
                  "null"
                ]
              },
              "severity": {
                "type": [
                  "string",
                  "null"
                ]
              },
              "sourceSurface": {
                "type": [
                  "string",
                  "null"
                ]
              }
            },
            "type": "object"
          },
          "type": "array"
        },
        "highestSeverity": {
          "type": [
            "string",
            "null"
          ]
        },
        "requiresHumanReview": {
          "type": [
            "boolean",
            "null"
          ]
        },
        "summaryVersion": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "type": [
        "object",
        "null"
      ]
    },
    "checklistScore": {
      "type": [
        "number",
        "null"
      ]
    },
    "decisionBoundary": {
      "const": "no-ngra-decision-policy"
    },
    "evidenceBasis": {
      "additionalProperties": true,
      "properties": {
        "basisType": {
          "type": [
            "string",
            "null"
          ]
        },
        "inVivoSupportStatus": {
          "type": [
            "string",
            "null"
          ]
        },
        "iviveLinkageStatus": {
          "type": [
            "string",
            "null"
          ]
        },
        "parameterizationBasis": {
          "type": [
            "string",
            "null"
          ]
        },
        "populationVariabilityStatus": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "type": [
        "object",
        "null"
      ]
    },
    "evidenceStatus": {
      "minLength": 1,
      "type": "string"
    },
    "executableVerificationStatus": {
      "type": [
        "string",
        "null"
      ]
    },
    "exportBlockPolicy": {
      "additionalProperties": true,
      "properties": {
        "blockReasons": {
          "items": {
            "additionalProperties": true,
            "properties": {
              "appliesTo": {
                "$ref": "#/$defs/stringArray"
              },
              "code": {
                "type": [
                  "string",
                  "null"
                ]
              },
              "currentStatus": {
                "type": [
                  "string",
                  "null"
                ]
              },
              "message": {
                "type": [
                  "string",
                  "null"
                ]
              },
              "requiredFields": {
                "$ref": "#/$defs/stringArray"
              },
              "severity": {
                "type": [
                  "string",
                  "null"
                ]
              }
            },
            "type": "object"
          },
          "type": "array"
        },
        "blockedViewModes": {
          "$ref": "#/$defs/stringArray"
        },
        "contextualizedRenderOnly": {
          "type": [
            "boolean",
            "null"
          ]
        },
        "defaultAction": {
          "type": [
            "string",
            "null"
          ]
        },
        "notes": {
          "$ref": "#/$defs/stringArray"
        },
        "policyVersion": {
          "type": [
            "string",
            "null"
          ]
        },
        "requiredFields": {
          "$ref": "#/$defs/stringArray"
        },
        "workflow": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "type": [
        "object",
        "null"
      ]
    },
    "label": {
      "type": [
        "string",
        "null"
      ]
    },
    "limitations": {
      "$ref": "#/$defs/stringArray"
    },
    "missingEvidenceCount": {
      "minimum": 0,
      "type": "integer"
    },
    "objectId": {
      "minLength": 1,
      "type": "string"
    },
    "objectType": {
      "const": "pbpkQualificationSummary.v1"
    },
    "oecdReadiness": {
      "minLength": 1,
      "type": "string"
    },
    "performanceEvidenceBoundary": {
      "type": [
        "string",
        "null"
      ]
    },
    "platformClass": {
      "type": [
        "string",
        "null"
      ]
    },
    "profileSource": {
      "type": [
        "string",
        "null"
      ]
    },
    "qualificationLevel": {
      "minLength": 1,
      "type": "string"
    },
    "requiredExternalInputs": {
      "$ref": "#/$defs/stringArray"
    },
    "reviewStatus": {
      "additionalProperties": true,
      "properties": {
        "declaredStatus": {
          "type": [
            "string",
            "null"
          ]
        },
        "focusTopics": {
          "$ref": "#/$defs/stringArray"
        },
        "priorUseCount": {
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "requiresReviewerAttention": {
          "type": [
            "boolean",
            "null"
          ]
        },
        "resolvedDissentCount": {
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "reviewRecordCount": {
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "revisionEntryCount": {
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "revisionStatus": {
          "type": [
            "string",
            "null"
          ]
        },
        "status": {
          "type": [
            "string",
            "null"
          ]
        },
        "summary": {
          "type": [
            "string",
            "null"
          ]
        },
        "unresolvedDissentCount": {
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        }
      },
      "type": [
        "object",
        "null"
      ]
    },
    "riskAssessmentReady": {
      "type": "boolean"
    },
    "scientificProfile": {
      "type": "boolean"
    },
    "simulationId": {
      "type": [
        "string",
        "null"
      ]
    },
    "sourcePlatform": {
      "type": [
        "string",
        "null"
      ]
    },
    "state": {
      "minLength": 1,
      "type": "string"
    },
    "summary": {
      "type": [
        "string",
        "null"
      ]
    },
    "supports": {
      "additionalProperties": true,
      "properties": {
        "externalBerHandoff": {
          "type": "boolean"
        },
        "oecdDossierExport": {
          "type": "boolean"
        },
        "regulatoryDecision": {
          "type": "boolean"
        },
        "typedNgraHandoff": {
          "type": "boolean"
        }
      },
      "required": [
        "typedNgraHandoff",
        "oecdDossierExport",
        "externalBerHandoff",
        "regulatoryDecision"
      ],
      "type": "object"
    },
    "validationDecision": {
      "type": [
        "string",
        "null"
      ]
    },
    "validationReferences": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "withinDeclaredContext": {
      "type": [
        "boolean",
        "null"
      ]
    },
    "workflowClaimBoundaries": {
      "additionalProperties": true,
      "properties": {
        "directRegulatoryDoseDerivation": {
          "type": [
            "string",
            "null"
          ]
        },
        "exposureLedPrioritization": {
          "type": [
            "string",
            "null"
          ]
        },
        "forwardDosimetry": {
          "type": [
            "string",
            "null"
          ]
        },
        "reverseDosimetry": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "type": [
        "object",
        "null"
      ]
    }
  },
  "required": [
    "objectType",
    "objectId",
    "backend",
    "assessmentBoundary",
    "decisionBoundary",
    "state",
    "qualificationLevel",
    "oecdReadiness",
    "evidenceStatus",
    "missingEvidenceCount",
    "supports",
    "requiredExternalInputs",
    "limitations"
  ],
  "title": "pbpkQualificationSummary.v1",
  "type": "object"
}
""",
    'pointOfDepartureReference.v1': r"""
{
  "$defs": {
    "backend": {
      "enum": [
        "ospsuite",
        "rxode2",
        "external-import"
      ],
      "type": "string"
    },
    "nullableStringArray": {
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "stringArray": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "trueDoseAdjustment": {
      "additionalProperties": true,
      "properties": {
        "applied": {
          "type": "boolean"
        },
        "basis": {
          "type": [
            "string",
            "null"
          ]
        },
        "summary": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "applied"
      ],
      "type": "object"
    }
  },
  "$id": "https://raw.githubusercontent.com/ToxMCP/pbpk-mcp/main/schemas/pointOfDepartureReference.v1.json",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": true,
  "description": "Typed external point-of-departure reference emitted by PBPK MCP.",
  "properties": {
    "assessmentBoundary": {
      "const": "external-pod-reference-only"
    },
    "backend": {
      "$ref": "#/$defs/backend"
    },
    "basis": {
      "type": [
        "string",
        "null"
      ]
    },
    "bridgingMethod": {
      "type": [
        "string",
        "null"
      ]
    },
    "decisionBoundary": {
      "const": "pod-interpretation-and-ber-policy-owned-by-external-orchestrator"
    },
    "decisionOwner": {
      "const": "external-orchestrator"
    },
    "metric": {
      "type": [
        "string",
        "null"
      ]
    },
    "objectId": {
      "minLength": 1,
      "type": "string"
    },
    "objectType": {
      "const": "pointOfDepartureReference.v1"
    },
    "originClassification": {
      "type": [
        "string",
        "null"
      ]
    },
    "podRef": {
      "type": [
        "string",
        "null"
      ]
    },
    "primarySourceVerified": {
      "type": [
        "boolean",
        "null"
      ]
    },
    "requiredExternalInputs": {
      "$ref": "#/$defs/stringArray"
    },
    "simulationId": {
      "type": [
        "string",
        "null"
      ]
    },
    "source": {
      "type": [
        "string",
        "null"
      ]
    },
    "sourceChain": {
      "$ref": "#/$defs/nullableStringArray"
    },
    "sourcePlatform": {
      "type": [
        "string",
        "null"
      ]
    },
    "status": {
      "enum": [
        "attached-external-reference",
        "not-attached"
      ],
      "type": "string"
    },
    "summary": {
      "type": [
        "string",
        "null"
      ]
    },
    "supports": {
      "additionalProperties": true,
      "properties": {
        "decisionRecommendation": {
          "type": "boolean"
        },
        "externalBerCalculation": {
          "type": "boolean"
        },
        "metricMetadataAttached": {
          "type": "boolean"
        },
        "trueDoseMetadataAttached": {
          "type": "boolean"
        },
        "typedReference": {
          "type": "boolean"
        }
      },
      "required": [
        "typedReference",
        "metricMetadataAttached",
        "trueDoseMetadataAttached",
        "externalBerCalculation",
        "decisionRecommendation"
      ],
      "type": "object"
    },
    "trueDoseAdjustment": {
      "$ref": "#/$defs/trueDoseAdjustment"
    },
    "trueDoseAdjustmentApplied": {
      "type": "boolean"
    },
    "underlyingPrimarySourceRef": {
      "type": [
        "string",
        "null"
      ]
    },
    "unit": {
      "type": [
        "string",
        "null"
      ]
    },
    "value": {
      "type": [
        "number",
        "null"
      ]
    },
    "warnings": {
      "$ref": "#/$defs/stringArray"
    }
  },
  "required": [
    "objectType",
    "objectId",
    "backend",
    "assessmentBoundary",
    "decisionBoundary",
    "decisionOwner",
    "status",
    "trueDoseAdjustment",
    "trueDoseAdjustmentApplied",
    "supports",
    "requiredExternalInputs",
    "warnings"
  ],
  "title": "pointOfDepartureReference.v1",
  "type": "object"
}
""",
    'uncertaintyHandoff.v1': r"""
{
  "$defs": {
    "backend": {
      "enum": [
        "ospsuite",
        "rxode2",
        "external-import"
      ],
      "type": "string"
    },
    "stringArray": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "$id": "https://raw.githubusercontent.com/ToxMCP/pbpk-mcp/main/schemas/uncertaintyHandoff.v1.json",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": true,
  "description": "PBPK-to-cross-domain uncertainty handoff object emitted by PBPK MCP.",
  "properties": {
    "assessmentBoundary": {
      "const": "pbpk-to-cross-domain-uncertainty-handoff-only"
    },
    "backend": {
      "$ref": "#/$defs/backend"
    },
    "blockingReasons": {
      "$ref": "#/$defs/stringArray"
    },
    "decisionBoundary": {
      "const": "cross-domain-uncertainty-synthesis-owned-by-external-orchestrator"
    },
    "decisionOwner": {
      "const": "external-orchestrator"
    },
    "internalExposureEstimateRef": {
      "type": [
        "string",
        "null"
      ]
    },
    "objectId": {
      "minLength": 1,
      "type": "string"
    },
    "objectType": {
      "const": "uncertaintyHandoff.v1"
    },
    "pbpkQualificationSummaryRef": {
      "type": [
        "string",
        "null"
      ]
    },
    "pointOfDepartureReferenceRef": {
      "type": [
        "string",
        "null"
      ]
    },
    "requiredExternalInputs": {
      "$ref": "#/$defs/stringArray"
    },
    "simulationId": {
      "type": [
        "string",
        "null"
      ]
    },
    "sourcePlatform": {
      "type": [
        "string",
        "null"
      ]
    },
    "status": {
      "minLength": 1,
      "type": "string"
    },
    "supports": {
      "additionalProperties": true,
      "properties": {
        "crossDomainUncertaintySynthesis": {
          "type": "boolean"
        },
        "decisionRecommendation": {
          "type": "boolean"
        },
        "pbpkQualificationAttached": {
          "type": "boolean"
        },
        "pbpkUncertaintySummaryAttached": {
          "type": "boolean"
        },
        "typedUncertaintySemanticsAttached": {
          "type": "boolean"
        }
      },
      "required": [
        "pbpkQualificationAttached",
        "pbpkUncertaintySummaryAttached",
        "typedUncertaintySemanticsAttached",
        "crossDomainUncertaintySynthesis",
        "decisionRecommendation"
      ],
      "type": "object"
    },
    "uncertaintyRegisterReferenceRef": {
      "type": [
        "string",
        "null"
      ]
    },
    "uncertaintySummaryRef": {
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "objectType",
    "objectId",
    "backend",
    "assessmentBoundary",
    "decisionBoundary",
    "decisionOwner",
    "status",
    "supports",
    "requiredExternalInputs",
    "blockingReasons"
  ],
  "title": "uncertaintyHandoff.v1",
  "type": "object"
}
""",
    'uncertaintyRegisterReference.v1': r"""
{
  "$defs": {
    "backend": {
      "enum": [
        "ospsuite",
        "rxode2",
        "external-import"
      ],
      "type": "string"
    },
    "stringArray": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "$id": "https://raw.githubusercontent.com/ToxMCP/pbpk-mcp/main/schemas/uncertaintyRegisterReference.v1.json",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": true,
  "description": "Typed external uncertainty-register reference emitted by PBPK MCP.",
  "properties": {
    "assessmentBoundary": {
      "const": "external-uncertainty-register-reference-only"
    },
    "backend": {
      "$ref": "#/$defs/backend"
    },
    "decisionBoundary": {
      "const": "cross-domain-uncertainty-synthesis-owned-by-external-orchestrator"
    },
    "decisionOwner": {
      "const": "external-orchestrator"
    },
    "objectId": {
      "minLength": 1,
      "type": "string"
    },
    "objectType": {
      "const": "uncertaintyRegisterReference.v1"
    },
    "owner": {
      "type": [
        "string",
        "null"
      ]
    },
    "registerRef": {
      "type": [
        "string",
        "null"
      ]
    },
    "requiredExternalInputs": {
      "$ref": "#/$defs/stringArray"
    },
    "scope": {
      "type": [
        "string",
        "null"
      ]
    },
    "simulationId": {
      "type": [
        "string",
        "null"
      ]
    },
    "source": {
      "type": [
        "string",
        "null"
      ]
    },
    "sourcePlatform": {
      "type": [
        "string",
        "null"
      ]
    },
    "status": {
      "enum": [
        "attached-external-reference",
        "not-attached"
      ],
      "type": "string"
    },
    "summary": {
      "type": [
        "string",
        "null"
      ]
    },
    "supports": {
      "additionalProperties": true,
      "properties": {
        "crossDomainUncertaintySynthesis": {
          "type": "boolean"
        },
        "decisionRecommendation": {
          "type": "boolean"
        },
        "typedReference": {
          "type": "boolean"
        }
      },
      "required": [
        "typedReference",
        "crossDomainUncertaintySynthesis",
        "decisionRecommendation"
      ],
      "type": "object"
    },
    "warnings": {
      "$ref": "#/$defs/stringArray"
    }
  },
  "required": [
    "objectType",
    "objectId",
    "backend",
    "assessmentBoundary",
    "decisionBoundary",
    "decisionOwner",
    "status",
    "supports",
    "requiredExternalInputs",
    "warnings"
  ],
  "title": "uncertaintyRegisterReference.v1",
  "type": "object"
}
""",
    'uncertaintySummary.v1': r"""
{
  "$defs": {
    "backend": {
      "enum": [
        "ospsuite",
        "rxode2",
        "external-import"
      ],
      "type": "string"
    },
    "stringArray": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "$id": "https://raw.githubusercontent.com/ToxMCP/pbpk-mcp/main/schemas/uncertaintySummary.v1.json",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": true,
  "description": "PBPK-side uncertainty summary emitted by PBPK MCP.",
  "properties": {
    "assessmentBoundary": {
      "const": "pbpk-side-uncertainty-summary-only"
    },
    "backend": {
      "$ref": "#/$defs/backend"
    },
    "bundleMetadata": {
      "additionalProperties": true,
      "type": [
        "object",
        "null"
      ]
    },
    "decisionBoundary": {
      "const": "no-ngra-decision-policy"
    },
    "evidenceRowCount": {
      "minimum": 0,
      "type": "integer"
    },
    "evidenceSource": {
      "type": [
        "string",
        "null"
      ]
    },
    "hasResidualUncertainty": {
      "type": "boolean"
    },
    "hasSensitivityAnalysis": {
      "type": "boolean"
    },
    "hasVariabilityApproach": {
      "type": "boolean"
    },
    "hasVariabilityPropagation": {
      "type": "boolean"
    },
    "issueCount": {
      "minimum": 0,
      "type": "integer"
    },
    "objectId": {
      "minLength": 1,
      "type": "string"
    },
    "objectType": {
      "const": "uncertaintySummary.v1"
    },
    "requiredExternalInputs": {
      "$ref": "#/$defs/stringArray"
    },
    "residualUncertaintyStatus": {
      "type": [
        "string",
        "null"
      ]
    },
    "semanticCoverage": {
      "additionalProperties": true,
      "properties": {
        "declaredOnlyComponents": {
          "$ref": "#/$defs/stringArray"
        },
        "declaredOnlyRowCount": {
          "minimum": 0,
          "type": "integer"
        },
        "overallQuantificationStatus": {
          "minLength": 1,
          "type": "string"
        },
        "quantifiedComponents": {
          "$ref": "#/$defs/stringArray"
        },
        "quantifiedRowCount": {
          "minimum": 0,
          "type": "integer"
        },
        "residualUncertaintyQuantificationStatus": {
          "minLength": 1,
          "type": "string"
        },
        "residualUncertaintyType": {
          "minLength": 1,
          "type": "string"
        },
        "sensitivityQuantificationStatus": {
          "minLength": 1,
          "type": "string"
        },
        "sensitivityType": {
          "minLength": 1,
          "type": "string"
        },
        "variabilityQuantificationStatus": {
          "minLength": 1,
          "type": "string"
        },
        "variabilityType": {
          "minLength": 1,
          "type": "string"
        }
      },
      "required": [
        "overallQuantificationStatus",
        "variabilityType",
        "sensitivityType",
        "residualUncertaintyType",
        "variabilityQuantificationStatus",
        "sensitivityQuantificationStatus",
        "residualUncertaintyQuantificationStatus",
        "quantifiedRowCount",
        "declaredOnlyRowCount",
        "quantifiedComponents",
        "declaredOnlyComponents"
      ],
      "type": "object"
    },
    "sensitivityStatus": {
      "type": [
        "string",
        "null"
      ]
    },
    "simulationId": {
      "type": [
        "string",
        "null"
      ]
    },
    "sourcePlatform": {
      "type": [
        "string",
        "null"
      ]
    },
    "sources": {
      "$ref": "#/$defs/stringArray"
    },
    "status": {
      "minLength": 1,
      "type": "string"
    },
    "summary": {
      "type": [
        "string",
        "null"
      ]
    },
    "supports": {
      "additionalProperties": true,
      "properties": {
        "decisionRecommendation": {
          "type": "boolean"
        },
        "typedNgraHandoff": {
          "type": "boolean"
        },
        "typedUncertaintySemantics": {
          "type": "boolean"
        }
      },
      "required": [
        "typedUncertaintySemantics",
        "typedNgraHandoff",
        "decisionRecommendation"
      ],
      "type": "object"
    },
    "totalEvidenceRows": {
      "minimum": 0,
      "type": "integer"
    },
    "variabilityStatus": {
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "objectType",
    "objectId",
    "backend",
    "assessmentBoundary",
    "decisionBoundary",
    "status",
    "evidenceRowCount",
    "totalEvidenceRows",
    "semanticCoverage",
    "supports",
    "requiredExternalInputs"
  ],
  "title": "uncertaintySummary.v1",
  "type": "object"
}
""",
}

_SCHEMA_EXAMPLE_JSON = {
    'assessmentContext.v1': r"""
{
  "assessmentBoundary": "pbpk-context-alignment-only",
  "backend": "external-import",
  "contextOfUse": {
    "decisionContext": {
      "declared": null,
      "effective": "BER handoff",
      "requested": "BER handoff"
    },
    "regulatoryUse": {
      "declared": null,
      "effective": "research-only",
      "requested": "research-only"
    },
    "scientificPurpose": {
      "declared": null,
      "effective": "Tier 1 internal exposure screening",
      "requested": "Tier 1 internal exposure screening"
    }
  },
  "decisionBoundary": "no-ngra-decision-policy",
  "domain": {
    "compound": {
      "declared": null,
      "effective": null,
      "requested": null
    },
    "lifeStage": {
      "declared": null,
      "effective": null,
      "requested": null
    },
    "population": {
      "declared": "adult",
      "effective": "adult",
      "requested": "adult"
    },
    "route": {
      "declared": "oral",
      "effective": "oral",
      "requested": "oral"
    },
    "species": {
      "declared": "human",
      "effective": "human",
      "requested": "human"
    }
  },
  "doseScenario": null,
  "objectId": "gastroplus-assessment-context",
  "objectType": "assessmentContext.v1",
  "populationSupport": {
    "extrapolationPolicy": "outside-declared-population-context-requires-human-review",
    "supportedGenotypesOrPhenotypes": [],
    "supportedLifeStages": [],
    "supportedPhysiologyContexts": [],
    "supportedSpecies": [
      "human"
    ],
    "variabilityRepresentation": "not-declared"
  },
  "simulationId": null,
  "sourcePlatform": "GastroPlus",
  "supports": {
    "decisionRecommendation": false,
    "declaredProfileComparison": true,
    "requestContextAlignment": true,
    "typedNgraHandoff": true
  },
  "targetOutput": {
    "declared": [
      "Plasma|Parent|Concentration"
    ],
    "requested": "Plasma|Parent|Concentration"
  },
  "validationDecision": null,
  "workflowRole": {
    "downstreamOutputs": [
      "internal exposure estimates",
      "PBPK qualification and uncertainty handoff objects",
      "BER-ready input bundle when compatible external PoD metadata are attached"
    ],
    "nonGoals": [
      "standalone weight-of-evidence integration",
      "standalone exposure assessment ownership",
      "direct regulatory decision authority",
      "standalone hazard or AOP interpretation"
    ],
    "role": "pbpk-exposure-translation-and-internal-dose-support",
    "upstreamDependencies": [
      "dose scenario or exposure estimate defined outside PBPK MCP",
      "in vitro ADME or IVIVE parameterization evidence defined outside PBPK MCP",
      "bioactivity, point-of-departure, or NAM interpretation defined outside PBPK MCP"
    ],
    "workflow": "exposure-led-ngra"
  }
}
""",
    'berInputBundle.v1': r"""
{
  "assessmentBoundary": "external-ber-calculation-only",
  "backend": "external-import",
  "blockingReasons": [],
  "comparisonMetric": "cmax",
  "decisionBoundary": "ber-calculation-and-decision-owned-by-external-orchestrator",
  "decisionOwner": "external-orchestrator",
  "internalExposureEstimateRef": "gastroplus-internal-exposure-estimate",
  "internalExposureMetric": {
    "metric": "cmax",
    "outputPath": "Plasma|Parent|Concentration",
    "unit": "uM",
    "value": 3.2
  },
  "lineageFlags": {
    "internalExposureBridgingMethod": null,
    "internalExposureOriginClassification": "model_output",
    "internalExposurePrimarySourceVerified": true,
    "internalExposureReviewOnly": false,
    "internalExposureSourceChainLength": 2,
    "podOriginClassification": "primary_observation",
    "podPrimarySourceVerified": true,
    "podReviewOnly": false,
    "podSourceChainLength": 1
  },
  "objectId": "gastroplus-ber-input-bundle",
  "objectType": "berInputBundle.v1",
  "podMetadata": {
    "basis": "true-dose-adjusted",
    "metric": "cmax",
    "ref": "pod-001",
    "source": "httr-benchmark",
    "summary": null,
    "unit": "uM",
    "value": null
  },
  "podRef": "pod-001",
  "pointOfDepartureReferenceRef": "gastroplus-point-of-departure-reference",
  "qualificationSummaryRef": "gastroplus-qualification-summary",
  "requiredExternalInputs": [
    "BER calculation and decision policy outside PBPK MCP"
  ],
  "simulationId": null,
  "sourcePlatform": "GastroPlus",
  "status": "ready-for-external-ber-calculation",
  "supports": {
    "decisionRecommendation": false,
    "externalBerCalculation": true,
    "externalPodReferenceAttached": true,
    "internalExposureMetricAttached": true,
    "trueDoseMetadataAttached": true
  },
  "trueDoseAdjustment": {
    "applied": true,
    "basis": "free-concentration",
    "summary": "Normalized to free concentration"
  },
  "trueDoseAdjustmentApplied": true,
  "uncertaintySummaryRef": "gastroplus-uncertainty-summary",
  "warnings": []
}
""",
    'internalExposureEstimate.v1': r"""
{
  "analyte": null,
  "assessmentBoundary": "pbpk-side-internal-exposure-estimate-only",
  "backend": "external-import",
  "bridgingMethod": null,
  "candidateOutputCount": 1,
  "candidateOutputs": [
    {
      "auc0Tlast": 10.5,
      "aucUnitBasis": "uM*h",
      "cmax": 3.2,
      "outputPath": "Plasma|Parent|Concentration",
      "pointCount": 0,
      "tmax": 1.5,
      "unit": "uM"
    }
  ],
  "candidateOutputsTruncated": false,
  "decisionBoundary": "no-ngra-decision-policy",
  "distribution": null,
  "doseScenario": null,
  "objectId": "gastroplus-internal-exposure-estimate",
  "objectType": "internalExposureEstimate.v1",
  "originClassification": "model_output",
  "population": "adult",
  "primarySourceVerified": true,
  "requestedTargetOutput": "Plasma|Parent|Concentration",
  "resultsId": null,
  "route": "oral",
  "selectedOutput": {
    "auc0Tlast": 10.5,
    "aucUnitBasis": "uM*h",
    "cmax": 3.2,
    "outputPath": "Plasma|Parent|Concentration",
    "pointCount": 0,
    "tmax": 1.5,
    "unit": "uM"
  },
  "selectionStatus": "explicit",
  "simulationId": null,
  "source": "external-import",
  "sourceChain": [
    "GastroPlus run GP-001",
    "Validated external PBPK output export"
  ],
  "sourcePlatform": "GastroPlus",
  "species": "human",
  "status": "available",
  "supports": {
    "decisionRecommendation": false,
    "deterministicMetricSelection": true,
    "externalBerHandoff": true,
    "populationDistributionSummary": false
  },
  "underlyingPrimarySourceRef": "GP-001",
  "warnings": []
}
""",
    'pbpkQualificationSummary.v1': r"""
{
  "assessmentBoundary": "external-pbpk-normalization-only",
  "backend": "external-import",
  "cautionSummary": {
    "advisoryCount": 1,
    "blockingCount": 3,
    "blockingRecommended": true,
    "cautions": [
      {
        "cautionType": "summary-transport-risk",
        "code": "detached-summary-overread",
        "currentStatus": "detached-summary-unsafe",
        "handling": "blocking",
        "message": "Thin report cards, screenshots, or forwarded imported summaries can detach the trust-bearing PBPK label from the caveats it needs.",
        "requiresHumanReview": true,
        "scope": "summary-surface",
        "severity": "high",
        "sourceSurface": "exportBlockPolicy"
      },
      {
        "cautionType": "decision-overclaim-risk",
        "code": "direct-regulatory-dose-derivation-blocked",
        "currentStatus": "not-supported",
        "handling": "blocking",
        "message": "Imported PBPK outputs should not be presented as direct regulatory dose derivations or final decision recommendations.",
        "requiresHumanReview": true,
        "scope": "workflow-claim",
        "severity": "high",
        "sourceSurface": "workflowClaimBoundaries"
      },
      {
        "cautionType": "decision-overclaim-risk",
        "code": "risk-assessment-ready-overclaim",
        "currentStatus": "research-use",
        "handling": "blocking",
        "message": "Imported qualification remains bounded, so decision-ready or regulatory-ready framing should stay blocked.",
        "requiresHumanReview": true,
        "scope": "workflow-claim",
        "severity": "high",
        "sourceSurface": "qualificationState"
      },
      {
        "cautionType": "parameter-transfer-uncertainty",
        "code": "parameter-transfer-uncertainty",
        "currentStatus": "in-vitro-adme-and-literature",
        "handling": "advisory",
        "message": "Parameterization depends on transferred, literature-derived, or default assumptions, so parameter-transfer uncertainty should be reviewed before stronger claims.",
        "requiresHumanReview": true,
        "scope": "model",
        "severity": "medium",
        "sourceSurface": "evidenceBasis"
      }
    ],
    "highestSeverity": "high",
    "requiresHumanReview": true,
    "summaryVersion": "pbpk-caution-summary.v1"
  },
  "checklistScore": null,
  "decisionBoundary": "no-ngra-decision-policy",
  "evidenceBasis": {
    "basisType": "external-imported",
    "inVivoSupportStatus": "no-direct-in-vivo-support",
    "iviveLinkageStatus": "external-ivive-linkage-declared",
    "parameterizationBasis": "in-vitro-adme-and-literature",
    "populationVariabilityStatus": "declared-or-characterized"
  },
  "evidenceStatus": "checked",
  "executableVerificationStatus": "checked",
  "exportBlockPolicy": {
    "blockReasons": [
      {
        "appliesTo": [
          "report-card",
          "screenshot",
          "chat-snippet",
          "forwarded-bundle",
          "thin-api-response"
        ],
        "code": "detached-summary-blocked",
        "currentStatus": "high",
        "message": "Block lossy report cards, screenshots, chat snippets, or forwarded bundles when qualification state, review status, evidence basis, claim boundaries, and anti-misread guidance cannot travel with them.",
        "requiredFields": [
          "qualificationState",
          "reviewStatus",
          "evidenceBasis",
          "claimBoundaries",
          "misreadRiskSummary.plainLanguageSummary",
          "summaryTransportRisk.plainLanguageSummary"
        ],
        "severity": "high"
      },
      {
        "appliesTo": [
          "regulatory-dose-claim",
          "regulatory-decision-summary",
          "decision-recommendation"
        ],
        "code": "direct-regulatory-dose-derivation-blocked",
        "currentStatus": "not-supported",
        "message": "Block downstream presentations that frame this PBPK output as a direct regulatory dose derivation or final decision recommendation.",
        "severity": "high"
      }
    ],
    "blockedViewModes": [
      "report-card",
      "screenshot",
      "chat-snippet",
      "forwarded-bundle",
      "thin-api-response"
    ],
    "contextualizedRenderOnly": true,
    "defaultAction": "block-lossy-or-decision-leaning-exports",
    "notes": [
      "This policy is descriptive and machine-readable so analyst-facing clients can refuse unsafe thin views.",
      "Imported or operator-reviewed state does not create regulatory decision authority inside PBPK MCP."
    ],
    "policyVersion": "pbpk-export-block-policy.v1",
    "requiredFields": [
      "qualificationState",
      "reviewStatus",
      "evidenceBasis",
      "claimBoundaries",
      "misreadRiskSummary.plainLanguageSummary",
      "summaryTransportRisk.plainLanguageSummary"
    ],
    "workflow": "exposure-led-ngra"
  },
  "label": "Research Use",
  "limitations": [
    "Imported performance evidence is limited to runtime or internal supporting evidence."
  ],
  "missingEvidenceCount": 0,
  "objectId": "gastroplus-qualification-summary",
  "objectType": "pbpkQualificationSummary.v1",
  "oecdReadiness": "external-imported",
  "performanceEvidenceBoundary": "runtime-or-internal-evidence-only",
  "platformClass": "commercial",
  "profileSource": "external-import",
  "qualificationLevel": "L2",
  "requiredExternalInputs": [
    "higher-level NGRA decision policy or orchestrator outside PBPK MCP",
    "observed-vs-predicted, predictive-dataset, or external qualification evidence"
  ],
  "reviewStatus": {
    "declaredStatus": "unreported",
    "focusTopics": [],
    "priorUseCount": 0,
    "requiresReviewerAttention": true,
    "resolvedDissentCount": 0,
    "reviewRecordCount": 0,
    "revisionEntryCount": 0,
    "revisionStatus": null,
    "status": "not-declared",
    "summary": "No peer-review, reviewer stance, or prior-use workflow metadata are declared.",
    "unresolvedDissentCount": 0
  },
  "riskAssessmentReady": false,
  "scientificProfile": true,
  "simulationId": null,
  "sourcePlatform": "GastroPlus",
  "state": "research-use",
  "summary": "External PBPK qualification metadata were normalized without executing the upstream platform.",
  "supports": {
    "executableVerification": false,
    "externalBerHandoff": true,
    "externalImportNormalization": true,
    "manifestValidation": false,
    "nativeExecution": false,
    "oecdDossierExport": true,
    "preflightValidation": false,
    "regulatoryDecision": false,
    "typedNgraHandoff": true
  },
  "validationDecision": null,
  "validationReferences": [],
  "withinDeclaredContext": null,
  "workflowClaimBoundaries": {
    "directRegulatoryDoseDerivation": "not-supported",
    "exposureLedPrioritization": "supported-only-as-pbpk-substrate-with-external-orchestrator",
    "forwardDosimetry": "external-imported-not-executed-by-pbpk-mcp",
    "reverseDosimetry": "not-performed-directly-external-workflow-required"
  }
}
""",
    'pointOfDepartureReference.v1': r"""
{
  "assessmentBoundary": "external-pod-reference-only",
  "backend": "external-import",
  "basis": "true-dose-adjusted",
  "bridgingMethod": null,
  "decisionBoundary": "pod-interpretation-and-ber-policy-owned-by-external-orchestrator",
  "decisionOwner": "external-orchestrator",
  "metric": "cmax",
  "objectId": "gastroplus-point-of-departure-reference",
  "objectType": "pointOfDepartureReference.v1",
  "originClassification": "primary_observation",
  "podRef": "pod-001",
  "primarySourceVerified": true,
  "requiredExternalInputs": [
    "PoD interpretation and suitability assessment outside PBPK MCP",
    "BER calculation and decision policy outside PBPK MCP"
  ],
  "simulationId": null,
  "source": "httr-benchmark",
  "sourceChain": [
    "HTTR benchmark dataset pod-001"
  ],
  "sourcePlatform": "GastroPlus",
  "status": "attached-external-reference",
  "summary": null,
  "supports": {
    "decisionRecommendation": false,
    "externalBerCalculation": false,
    "metricMetadataAttached": true,
    "trueDoseMetadataAttached": true,
    "typedReference": true
  },
  "trueDoseAdjustment": {
    "applied": true,
    "basis": "free-concentration",
    "summary": "Normalized to free concentration"
  },
  "trueDoseAdjustmentApplied": true,
  "underlyingPrimarySourceRef": "pod-001",
  "unit": "uM",
  "value": null,
  "warnings": []
}
""",
    'uncertaintyHandoff.v1': r"""
{
  "assessmentBoundary": "pbpk-to-cross-domain-uncertainty-handoff-only",
  "backend": "external-import",
  "blockingReasons": [],
  "decisionBoundary": "cross-domain-uncertainty-synthesis-owned-by-external-orchestrator",
  "decisionOwner": "external-orchestrator",
  "internalExposureEstimateRef": "gastroplus-internal-exposure-estimate",
  "objectId": "gastroplus-uncertainty-handoff",
  "objectType": "uncertaintyHandoff.v1",
  "pbpkQualificationSummaryRef": "gastroplus-qualification-summary",
  "pointOfDepartureReferenceRef": "gastroplus-point-of-departure-reference",
  "requiredExternalInputs": [
    "cross-domain uncertainty synthesis outside PBPK MCP",
    "exposure-scenario uncertainty outside PBPK MCP",
    "PoD or NAM uncertainty outside PBPK MCP"
  ],
  "simulationId": null,
  "sourcePlatform": "GastroPlus",
  "status": "ready-for-cross-domain-uncertainty-synthesis",
  "supports": {
    "classifiedResidualUncertaintySummaryAttached": true,
    "classifiedVariabilitySummaryAttached": true,
    "crossDomainUncertaintySynthesis": false,
    "decisionRecommendation": false,
    "internalExposureContextAttached": true,
    "pbpkQualificationAttached": true,
    "pbpkUncertaintySummaryAttached": true,
    "pointOfDepartureReferenceAttached": true,
    "quantifiedPbpkResidualUncertainty": false,
    "quantifiedPbpkSensitivity": false,
    "quantifiedPbpkVariability": true,
    "residualUncertaintyTracked": true,
    "typedUncertaintySemanticsAttached": true,
    "uncertaintyRegisterReferenceAttached": true
  },
  "uncertaintyRegisterReferenceRef": "gastroplus-uncertainty-register-reference",
  "uncertaintySummaryRef": "gastroplus-uncertainty-summary"
}
""",
    'uncertaintyRegisterReference.v1': r"""
{
  "assessmentBoundary": "external-uncertainty-register-reference-only",
  "backend": "external-import",
  "decisionBoundary": "cross-domain-uncertainty-synthesis-owned-by-external-orchestrator",
  "decisionOwner": "external-orchestrator",
  "objectId": "gastroplus-uncertainty-register-reference",
  "objectType": "uncertaintyRegisterReference.v1",
  "owner": null,
  "registerRef": "unc-reg-001",
  "requiredExternalInputs": [
    "cross-domain uncertainty synthesis outside PBPK MCP"
  ],
  "scope": "tier-1-systemic",
  "simulationId": null,
  "source": "assessment-workbench",
  "sourcePlatform": "GastroPlus",
  "status": "attached-external-reference",
  "summary": null,
  "supports": {
    "crossDomainUncertaintySynthesis": false,
    "decisionRecommendation": false,
    "typedReference": true
  },
  "warnings": []
}
""",
    'uncertaintySummary.v1': r"""
{
  "assessmentBoundary": "pbpk-side-uncertainty-summary-only",
  "backend": "external-import",
  "bundleMetadata": null,
  "decisionBoundary": "no-ngra-decision-policy",
  "evidenceRowCount": 2,
  "evidenceSource": "external-import",
  "hasResidualUncertainty": true,
  "hasSensitivityAnalysis": false,
  "hasVariabilityApproach": false,
  "hasVariabilityPropagation": true,
  "issueCount": 0,
  "objectId": "gastroplus-uncertainty-summary",
  "objectType": "uncertaintySummary.v1",
  "requiredExternalInputs": [
    "cross-domain uncertainty synthesis outside PBPK MCP"
  ],
  "residualUncertaintyStatus": "declared",
  "semanticCoverage": {
    "declaredOnlyComponents": [
      "residual-uncertainty"
    ],
    "declaredOnlyRowCount": 1,
    "overallQuantificationStatus": "partially-quantified",
    "quantifiedComponents": [
      "variability"
    ],
    "quantifiedRowCount": 1,
    "residualUncertaintyQuantificationStatus": "declared-only",
    "residualUncertaintyType": "declared-residual-uncertainty",
    "sensitivityQuantificationStatus": "unreported",
    "sensitivityType": "unreported",
    "variabilityQuantificationStatus": "quantified",
    "variabilityType": "aleatoric-or-population-variability"
  },
  "sensitivityStatus": "not-bundled",
  "simulationId": null,
  "sourcePlatform": "GastroPlus",
  "sources": [],
  "status": "declared",
  "summary": "Imported uncertainty summary",
  "supports": {
    "classifiedResidualUncertainty": true,
    "classifiedVariability": true,
    "crossDomainUncertaintyRegister": false,
    "decisionRecommendation": false,
    "qualitativeSummary": true,
    "quantifiedResidualUncertainty": false,
    "quantifiedSensitivity": false,
    "quantifiedVariability": true,
    "quantitativePropagation": true,
    "residualUncertaintyTracking": true,
    "sensitivityAnalysis": false,
    "typedNgraHandoff": true,
    "typedUncertaintySemantics": true,
    "variabilityCharacterization": false
  },
  "totalEvidenceRows": 2,
  "variabilityStatus": "propagated"
}
""",
}

def capability_matrix_document() -> dict[str, object]:
    return json.loads(_CAPABILITY_MATRIX_JSON)

def contract_manifest_document() -> dict[str, object]:
    return json.loads(_CONTRACT_MANIFEST_JSON)

def release_bundle_manifest_document() -> dict[str, object]:
    return json.loads(_RELEASE_BUNDLE_MANIFEST_JSON)

def schema_documents() -> dict[str, dict]:
    return {key: json.loads(value) for key, value in _SCHEMA_JSON.items()}

def schema_examples() -> dict[str, dict]:
    return {key: json.loads(value) for key, value in _SCHEMA_EXAMPLE_JSON.items()}
