# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name icu_plurals
%global full_version 2.4.0
%global pkgname icu-plurals-2

Name:           rust-icu-plurals-2
Version:        2.4.0
Release:        %autorelease
Summary:        Rust crate "icu_plurals"
License:        Unicode-3.0
URL:            https://icu4x.unicode.org
#!RemoteAsset:  sha256:2ef046647b445acf95ce0f8083fa292467d3df649959fa9a20f3f8abfd957c5d
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(fixed-decimal-0.7) >= 0.7.3
Requires:       crate(icu-provider-2/alloc) >= 2.4.0
Requires:       crate(zerovec-0.11/alloc) >= 0.11.9
Requires:       crate(zerovec-0.11/yoke) >= 0.11.9

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/icu-normalizer-data) = %{version}
Provides:       crate(%{pkgname}/unstable) = %{version}

%description
Source code for takopackized Rust crate "icu_plurals"

%package     -n %{name}+compiled-data
Summary:        Unicode Plural Rules categorizer for numeric input - feature "compiled_data" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(icu-locale-fallback-2) >= 2.4.0
Requires:       crate(icu-locale-fallback-2/compiled-data) >= 2.4.0
Requires:       crate(icu-plurals-data-2) >= 2.4.0
Requires:       crate(icu-provider-2/alloc) >= 2.4.0
Requires:       crate(icu-provider-2/baked) >= 2.4.0
Provides:       crate(%{pkgname}/compiled-data) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+compiled-data
This metapackage enables feature "compiled_data" for the Rust icu_plurals crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%package     -n %{name}+datagen
Summary:        Unicode Plural Rules categorizer for numeric input - feature "datagen"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(databake-0.2/derive) >= 0.2.0
Requires:       crate(icu-provider-2/alloc) >= 2.4.0
Requires:       crate(icu-provider-2/export) >= 2.4.0
Requires:       crate(zerovec-0.11/alloc) >= 0.11.9
Requires:       crate(zerovec-0.11/databake) >= 0.11.9
Requires:       crate(zerovec-0.11/yoke) >= 0.11.9
Provides:       crate(%{pkgname}/datagen) = %{version}

%description -n %{name}+datagen
This metapackage enables feature "datagen" for the Rust icu_plurals crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        Unicode Plural Rules categorizer for numeric input - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(displaydoc-0.2) >= 0.2.3
Requires:       crate(icu-provider-2/alloc) >= 2.4.0
Requires:       crate(icu-provider-2/serde) >= 2.4.0
Requires:       crate(serde-1/alloc) >= 1.0.220
Requires:       crate(serde-1/derive) >= 1.0.220
Requires:       crate(zerovec-0.11/alloc) >= 0.11.9
Requires:       crate(zerovec-0.11/serde) >= 0.11.9
Requires:       crate(zerovec-0.11/yoke) >= 0.11.9
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust icu_plurals crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
