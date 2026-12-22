# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name ts-rs
%global full_version 11.1.0
%global pkgname ts-rs-11

Name:           rust-ts-rs-11
Version:        11.1.0
Release:        %autorelease
Summary:        Rust crate "ts-rs"
License:        MIT
URL:            https://github.com/Aleph-Alpha/ts-rs
#!RemoteAsset:  sha256:4994acea2522cd2b3b85c1d9529a55991e3ad5e25cdcd3de9d505972c4379424
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(thiserror-2/default) >= 2.0.0
Requires:       crate(ts-rs-macros-11/default) >= 11.1.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/import-esm) = %{version}

%description
Source code for takopackized Rust crate "ts-rs"

%package     -n %{name}+bigdecimal
Summary:        Generate typescript bindings from rust types - feature "bigdecimal" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bigdecimal-0.0.13/default) >= 0.0.13
Requires:       crate(bigdecimal-0.0.13/serde) >= 0.0.13
Provides:       crate(%{pkgname}/bigdecimal) = %{version}
Provides:       crate(%{pkgname}/bigdecimal-impl) = %{version}

%description -n %{name}+bigdecimal
This metapackage enables feature "bigdecimal" for the Rust ts-rs crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "bigdecimal-impl" feature.

%package     -n %{name}+bson
Summary:        Generate typescript bindings from rust types - feature "bson" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bson-2/default) >= 2.0.0
Provides:       crate(%{pkgname}/bson) = %{version}
Provides:       crate(%{pkgname}/bson-uuid-impl) = %{version}

%description -n %{name}+bson
This metapackage enables feature "bson" for the Rust ts-rs crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "bson-uuid-impl" feature.

%package     -n %{name}+bytes
Summary:        Generate typescript bindings from rust types - feature "bytes" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bytes-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/bytes) = %{version}
Provides:       crate(%{pkgname}/bytes-impl) = %{version}

%description -n %{name}+bytes
This metapackage enables feature "bytes" for the Rust ts-rs crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "bytes-impl" feature.

%package     -n %{name}+chrono
Summary:        Generate typescript bindings from rust types - feature "chrono" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(chrono-0.4/default) >= 0.4.0
Provides:       crate(%{pkgname}/chrono) = %{version}
Provides:       crate(%{pkgname}/chrono-impl) = %{version}

%description -n %{name}+chrono
This metapackage enables feature "chrono" for the Rust ts-rs crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "chrono-impl" feature.

%package     -n %{name}+dprint-plugin-typescript
Summary:        Generate typescript bindings from rust types - feature "dprint-plugin-typescript" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(dprint-plugin-typescript-0.95/default) >= 0.95.0
Provides:       crate(%{pkgname}/dprint-plugin-typescript) = %{version}
Provides:       crate(%{pkgname}/format) = %{version}

%description -n %{name}+dprint-plugin-typescript
This metapackage enables feature "dprint-plugin-typescript" for the Rust ts-rs crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "format" feature.

%package     -n %{name}+heapless
Summary:        Generate typescript bindings from rust types - feature "heapless" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(heapless-0.7/default) >= 0.7.0
Provides:       crate(%{pkgname}/heapless) = %{version}
Provides:       crate(%{pkgname}/heapless-impl) = %{version}

%description -n %{name}+heapless
This metapackage enables feature "heapless" for the Rust ts-rs crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "heapless-impl" feature.

%package     -n %{name}+indexmap
Summary:        Generate typescript bindings from rust types - feature "indexmap" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(indexmap-2/default) >= 2.0.0
Provides:       crate(%{pkgname}/indexmap) = %{version}
Provides:       crate(%{pkgname}/indexmap-impl) = %{version}

%description -n %{name}+indexmap
This metapackage enables feature "indexmap" for the Rust ts-rs crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "indexmap-impl" feature.

%package     -n %{name}+no-serde-warnings
Summary:        Generate typescript bindings from rust types - feature "no-serde-warnings"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(ts-rs-macros-11/no-serde-warnings) >= 11.1.0
Provides:       crate(%{pkgname}/no-serde-warnings) = %{version}

%description -n %{name}+no-serde-warnings
This metapackage enables feature "no-serde-warnings" for the Rust ts-rs crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+ordered-float
Summary:        Generate typescript bindings from rust types - feature "ordered-float" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(ordered-float-3/default) >= 3.0.0
Provides:       crate(%{pkgname}/ordered-float) = %{version}
Provides:       crate(%{pkgname}/ordered-float-impl) = %{version}

%description -n %{name}+ordered-float
This metapackage enables feature "ordered-float" for the Rust ts-rs crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "ordered-float-impl" feature.

%package     -n %{name}+semver
Summary:        Generate typescript bindings from rust types - feature "semver" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(semver-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/semver) = %{version}
Provides:       crate(%{pkgname}/semver-impl) = %{version}

%description -n %{name}+semver
This metapackage enables feature "semver" for the Rust ts-rs crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "semver-impl" feature.

%package     -n %{name}+serde-compat
Summary:        Generate typescript bindings from rust types - feature "serde-compat" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(ts-rs-macros-11/serde-compat) >= 11.1.0
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/serde-compat) = %{version}

%description -n %{name}+serde-compat
This metapackage enables feature "serde-compat" for the Rust ts-rs crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%package     -n %{name}+serde-json
Summary:        Generate typescript bindings from rust types - feature "serde_json" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-json-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/serde-json) = %{version}
Provides:       crate(%{pkgname}/serde-json-impl) = %{version}

%description -n %{name}+serde-json
This metapackage enables feature "serde_json" for the Rust ts-rs crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "serde-json-impl" feature.

%package     -n %{name}+smol-str
Summary:        Generate typescript bindings from rust types - feature "smol_str" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(smol-str-0.3/default) >= 0.3.0
Provides:       crate(%{pkgname}/smol-str) = %{version}
Provides:       crate(%{pkgname}/smol-str-impl) = %{version}

%description -n %{name}+smol-str
This metapackage enables feature "smol_str" for the Rust ts-rs crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "smol_str-impl" feature.

%package     -n %{name}+tokio
Summary:        Generate typescript bindings from rust types - feature "tokio" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(tokio-1/default) >= 1.0.0
Requires:       crate(tokio-1/sync) >= 1.0.0
Provides:       crate(%{pkgname}/tokio) = %{version}
Provides:       crate(%{pkgname}/tokio-impl) = %{version}

%description -n %{name}+tokio
This metapackage enables feature "tokio" for the Rust ts-rs crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "tokio-impl" feature.

%package     -n %{name}+url
Summary:        Generate typescript bindings from rust types - feature "url" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(url-2/default) >= 2.0.0
Provides:       crate(%{pkgname}/url) = %{version}
Provides:       crate(%{pkgname}/url-impl) = %{version}

%description -n %{name}+url
This metapackage enables feature "url" for the Rust ts-rs crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "url-impl" feature.

%package     -n %{name}+uuid
Summary:        Generate typescript bindings from rust types - feature "uuid" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(uuid-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/uuid) = %{version}
Provides:       crate(%{pkgname}/uuid-impl) = %{version}

%description -n %{name}+uuid
This metapackage enables feature "uuid" for the Rust ts-rs crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "uuid-impl" feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
