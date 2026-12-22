# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name jsonwebtoken
%global full_version 9.3.1
%global pkgname jsonwebtoken-9

Name:           rust-jsonwebtoken-9
Version:        9.3.1
Release:        %autorelease
Summary:        Rust crate "jsonwebtoken"
License:        MIT
URL:            https://github.com/Keats/jsonwebtoken
#!RemoteAsset:  sha256:5a87cc7a48537badeae96744432de36f4be2b4a34a05a5ef32e9dd8a1c169dde
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(base64-0.22/default) >= 0.22.0
Requires:       crate(js-sys-0.3/default) >= 0.3.0
Requires:       crate(ring-0.17/default) >= 0.17.4
Requires:       crate(ring-0.17/std) >= 0.17.4
Requires:       crate(ring-0.17/wasm32-unknown-unknown-js) >= 0.17.4
Requires:       crate(serde-1/default) >= 1.0.0
Requires:       crate(serde-1/derive) >= 1.0.0
Requires:       crate(serde-json-1/default) >= 1.0.0

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "jsonwebtoken"

%package     -n %{name}+pem
Summary:        Create and decode JWTs in a strongly typed way - feature "pem"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(pem-3/default) >= 3.0.0
Provides:       crate(%{pkgname}/pem) = %{version}

%description -n %{name}+pem
This metapackage enables feature "pem" for the Rust jsonwebtoken crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+simple-asn1
Summary:        Create and decode JWTs in a strongly typed way - feature "simple_asn1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(simple-asn1-0.6/default) >= 0.6.0
Provides:       crate(%{pkgname}/simple-asn1) = %{version}

%description -n %{name}+simple-asn1
This metapackage enables feature "simple_asn1" for the Rust jsonwebtoken crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+use-pem
Summary:        Create and decode JWTs in a strongly typed way - feature "use_pem" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/pem) = %{version}
Requires:       crate(%{pkgname}/simple-asn1) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/use-pem) = %{version}

%description -n %{name}+use-pem
This metapackage enables feature "use_pem" for the Rust jsonwebtoken crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
