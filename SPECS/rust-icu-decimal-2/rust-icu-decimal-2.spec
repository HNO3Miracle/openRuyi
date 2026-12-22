# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name icu_decimal
%global full_version 2.4.0
%global pkgname icu-decimal-2

Name:           rust-icu-decimal-2
Version:        2.4.0
Release:        %autorelease
Summary:        Rust crate "icu_decimal"
License:        Unicode-3.0
URL:            https://icu4x.unicode.org
#!RemoteAsset:  sha256:1150ad5e272740670464934ee76facda43ef2e11f85c27b7ba76ccb33edf2d05
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(displaydoc-0.2) >= 0.2.3
Requires:       crate(fixed-decimal-0.7) >= 0.7.3
Requires:       crate(icu-locale-core-2) >= 2.4.0
Requires:       crate(icu-provider-2) >= 2.4.0
Requires:       crate(writeable-0.6) >= 0.6.4
Requires:       crate(zerovec-0.11/alloc) >= 0.11.9

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "icu_decimal"

%package     -n %{name}+alloc
Summary:        API for formatting basic decimal numbers in a locale-sensitive way - feature "alloc"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/alloc) >= 1.0.220
Requires:       crate(serde-1/derive) >= 1.0.220
Requires:       crate(zerovec-0.11/alloc) >= 0.11.9
Provides:       crate(%{pkgname}/alloc) = %{version}

%description -n %{name}+alloc
This metapackage enables feature "alloc" for the Rust icu_decimal crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+compiled-data
Summary:        API for formatting basic decimal numbers in a locale-sensitive way - feature "compiled_data" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(icu-decimal-data-2) >= 2.4.0
Requires:       crate(icu-locale-fallback-2) >= 2.4.0
Requires:       crate(icu-locale-fallback-2/compiled-data) >= 2.4.0
Requires:       crate(icu-plurals-2/compiled-data) >= 2.4.0
Requires:       crate(icu-provider-2/baked) >= 2.4.0
Provides:       crate(%{pkgname}/compiled-data) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+compiled-data
This metapackage enables feature "compiled_data" for the Rust icu_decimal crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%package     -n %{name}+datagen
Summary:        API for formatting basic decimal numbers in a locale-sensitive way - feature "datagen"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/alloc) = %{version}
Requires:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(databake-0.2/derive) >= 0.2.0
Requires:       crate(icu-plurals-2/datagen) >= 2.4.0
Requires:       crate(icu-provider-2/export) >= 2.4.0
Requires:       crate(zerovec-0.11/alloc) >= 0.11.9
Requires:       crate(zerovec-0.11/databake) >= 0.11.9
Provides:       crate(%{pkgname}/datagen) = %{version}

%description -n %{name}+datagen
This metapackage enables feature "datagen" for the Rust icu_decimal crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+ryu
Summary:        API for formatting basic decimal numbers in a locale-sensitive way - feature "ryu"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(fixed-decimal-0.7/ryu) >= 0.7.3
Provides:       crate(%{pkgname}/ryu) = %{version}

%description -n %{name}+ryu
This metapackage enables feature "ryu" for the Rust icu_decimal crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        API for formatting basic decimal numbers in a locale-sensitive way - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/alloc) = %{version}
Requires:       crate(icu-pattern-0.5/serde) >= 0.5.1
Requires:       crate(icu-pattern-0.5/zerovec) >= 0.5.1
Requires:       crate(icu-plurals-2/serde) >= 2.4.0
Requires:       crate(icu-provider-2/serde) >= 2.4.0
Requires:       crate(serde-1/derive) >= 1.0.220
Requires:       crate(zerovec-0.11/alloc) >= 0.11.9
Requires:       crate(zerovec-0.11/serde) >= 0.11.9
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust icu_decimal crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+unstable
Summary:        API for formatting basic decimal numbers in a locale-sensitive way - feature "unstable"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(icu-pattern-0.5/zerovec) >= 0.5.1
Requires:       crate(icu-plurals-2) >= 2.4.0
Provides:       crate(%{pkgname}/unstable) = %{version}

%description -n %{name}+unstable
This metapackage enables feature "unstable" for the Rust icu_decimal crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
