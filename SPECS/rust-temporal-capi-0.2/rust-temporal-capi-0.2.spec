# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name temporal_capi
%global full_version 0.2.6
%global pkgname temporal-capi-0.2

Name:           rust-temporal-capi-0.2
Version:        0.2.6
Release:        %autorelease
Summary:        Rust crate "temporal_capi"
License:        MIT OR Apache-2.0
URL:            https://github.com/boa-dev/temporal
#!RemoteAsset:  sha256:f48eb9ca4ca22caaa48d1e7a534ad3fd598a23d1a71945e8ad5ac0be501fa5f2
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(diplomat-0.16) >= 0.16.0
Requires:       crate(diplomat-runtime-0.15) >= 0.15.2
Requires:       crate(icu-calendar-2) >= 2.2.1
Requires:       crate(icu-locale-core-2/default) >= 2.1.0
Requires:       crate(num-traits-0.2) >= 0.2.19
Requires:       crate(temporal-rs-0.2) >= 0.2.6
Requires:       crate(timezone-provider-0.2) >= 0.2.6
Requires:       crate(writeable-0.6/default) >= 0.6.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "temporal_capi"

%package     -n %{name}+compiled-data
Summary:        C interface to temporal_rs - feature "compiled_data"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(temporal-rs-0.2/compiled-data) >= 0.2.6
Provides:       crate(%{pkgname}/compiled-data) = %{version}

%description -n %{name}+compiled-data
This metapackage enables feature "compiled_data" for the Rust temporal_capi crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+zoneinfo64
Summary:        C interface to temporal_rs - feature "zoneinfo64"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(timezone-provider-0.2/zoneinfo64) >= 0.2.6
Requires:       crate(zoneinfo64-0.3/default) >= 0.3.0
Provides:       crate(%{pkgname}/zoneinfo64) = %{version}

%description -n %{name}+zoneinfo64
This metapackage enables feature "zoneinfo64" for the Rust temporal_capi crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
